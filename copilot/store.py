"""Deterministic store queries and money rules."""
from datetime import date
from pathlib import Path
import json
import re
from .safety import mask_pii
from .config import store_today

CATEGORIES = ('order_status','refund','delivery_problem','product_question','complaint','other')
PRIORITIES = ('low','normal','high','urgent')
REASONS = {
 'damaged': {'fresh','grocery','household','electronics'},
 'wrong_item': {'fresh','grocery','household','electronics'},
 'missing': {'fresh','grocery','household','electronics'},
 'expired': {'fresh','grocery'}, 'not_working': {'electronics'},
 'changed_mind': {'grocery','household'},
}

def normalize_order_id(text: str) -> str | None:
    """Normalize only a full QB order identifier."""
    if not isinstance(text,str): return None
    match=re.fullmatch(r'\s*#?QB[\s-]?(\d{4})\s*',text,re.I)
    return f'QB-{match.group(1)}' if match else None

class Store:
    """One independent in-memory store of supplied fictional records."""
    def __init__(self,data_dir: str | Path='data',today: str | None=None):
        folder=Path(data_dir)
        self.data_dir=folder
        self.orders={o['order_id']:o for o in json.loads((folder/'orders.json').read_text(encoding='utf-8'))}
        self.products=json.loads((folder/'products.json').read_text(encoding='utf-8'))
        self.product_index={p['sku'].upper():p for p in self.products}
        self.today=date.fromisoformat(today or store_today())
        self.tickets: list[dict]=[]
        self.refunds: list[dict]=[]

    def get_order(self,order_id: str) -> dict | None:
        key=normalize_order_id(order_id)
        order=self.orders.get(key)
        if order is None: return None
        result=dict(order)
        digits=re.sub(r'\D','',order['phone'])
        result['phone']=f'{digits[:4]}-*****{digits[-2:]}'
        result['note']=mask_pii(order.get('note',''))
        result['items']=[]
        for item in order['items']:
            product=self.product_index.get(item['sku'].upper(),{})
            result['items'].append({**item,'name':product.get('name',item['sku']),
              'category':product.get('category','unknown'),'line_total':item['qty']*item['price']})
        return result

    def find_products(self,query: str) -> list[dict]:
        term=query.strip().casefold()
        if not term: return []
        return [dict(p) for p in self.products if term in p['name'].casefold() or term in p['sku'].casefold()][:5]

    def check_refund(self,order_id: str,sku: str,reason: str) -> dict:
        """Evaluate every refund rule without changing state."""
        order=self.get_order(order_id)
        def refused(message: str) -> dict: return {'eligible':False,'amount':0,'message':message}
        if order is None: return refused('Order not found')
        if order['status']!='delivered' or not order.get('delivered_on'): return refused('Order is not delivered')
        item=next((i for i in order['items'] if i['sku'].casefold()==sku.strip().casefold()),None)
        if item is None: return refused('Item is not in the order')
        normalized=re.sub(r'[\s-]+','_',reason.strip().casefold())
        if normalized not in REASONS: return refused('Invalid refund reason')
        if item['category'] not in REASONS[normalized]: return refused('Reason is not allowed for this category')
        age=(self.today-date.fromisoformat(order['delivered_on'])).days
        if age<0 or age>(1 if item['category']=='fresh' else 7): return refused('Refund window has passed')
        if any(r['order_id']==order['order_id'] and r['sku'].casefold()==item['sku'].casefold() for r in self.refunds):
            return refused('This item line was already refunded')
        return {'eligible':True,'amount':item['line_total'],'message':'Eligible for refund, subject to staff approval'}

    def issue_refund(self,order_id: str,sku: str,reason: str) -> dict:
        """Revalidate and record one item-line refund only if eligible."""
        decision=self.check_refund(order_id,sku,reason)
        if not decision['eligible']: return {'ok':False,'error':decision['message']}
        record={'refund_id':f'RF-{len(self.refunds)+1:04d}','order_id':normalize_order_id(order_id),
                'sku':sku.strip().upper(),'reason':re.sub(r'[\s-]+','_',reason.strip().casefold()),'amount':decision['amount']}
        self.refunds.append(record)
        return {'ok':True,'refund_id':record['refund_id'],'amount':record['amount']}

    def create_ticket(self,summary: str,category: str,priority: str,order_id: str | None=None) -> dict:
        """Validate a staff ticket and allocate its number on success."""
        if not isinstance(summary,str) or not 1<=len(summary.strip())<=200: return {'ok':False,'error':'Summary must have 1 to 200 characters'}
        if category not in CATEGORIES: return {'ok':False,'error':'Invalid category'}
        if priority not in PRIORITIES: return {'ok':False,'error':'Invalid priority'}
        canonical=normalize_order_id(order_id) if order_id is not None else None
        if order_id is not None and canonical not in self.orders: return {'ok':False,'error':'Order not found'}
        record={'ticket_id':f'T-{len(self.tickets)+1:04d}','summary':mask_pii(summary.strip()),
                'category':category,'priority':priority,'order_id':canonical}
        self.tickets.append(record)
        return {'ok':True,'ticket_id':record['ticket_id']}

    def list_tickets(self) -> list[dict]: return [dict(t) for t in self.tickets]
    def list_refunds(self) -> list[dict]: return [dict(r) for r in self.refunds]
