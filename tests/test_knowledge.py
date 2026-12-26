from contextlib import closing
from langchain_core.documents import Document
from copilot.knowledge import load_help_pages, split_pages, build_index, HelpSearch
from tests.fakes import fake_embeddings, memory_qdrant

def test_P4_fake_dimensions():
    assert len(fake_embeddings().embed_query('example')) == 64

def test_P4_local_memory_client():
    with closing(memory_qdrant()) as client:
        assert client.get_collections().collections == []

def test_P3_vector_local_config(monkeypatch, tmp_path):
    from copilot.config import get_vector_client
    monkeypatch.setenv('QDRANT_URL', '')
    monkeypatch.setenv('QDRANT_PATH', str(tmp_path / 'qdrant'))
    with closing(get_vector_client()) as client:
        assert client.get_collections().collections == []

def test_K1_load_help_pages():
    pages=load_help_pages()
    assert len(pages)==20
    assert all(d.metadata['file'].endswith('.md') and d.metadata['title'] for d in pages)

def test_K2_sections_and_bounds():
    p=Document(page_content='# Test\n## Heading\n'+'a'*2000, metadata={'file':'test.md','title':'Test'})
    chunks=split_pages([p],max_chars=120)
    assert all(0<len(d.page_content)<=120 for d in chunks)
    assert any(d.metadata['source']=='Test › Heading' for d in chunks)

def test_K2_small_chunks_progress():
    p=Document(page_content='x y '*100, metadata={'file':'a.md','title':'Example'})
    assert len(split_pages([p],max_chars=40))>1

def test_K3_K4_fake_dimension(tmp_path):
    (tmp_path/'x.md').write_text('# Test\n## Section\nExact text')
    with closing(memory_qdrant()) as c:
        result=build_index(c,fake_embeddings(),folder=tmp_path)
        assert result=={'pages':1,'chunks':1}
        assert c.get_collection('quickbasket_help').config.params.vectors.size==64

def test_K5_rebuild_idempotent():
    with closing(memory_qdrant()) as c:
        a=build_index(c,fake_embeddings()); b=build_index(c,fake_embeddings())
        assert a==b and a['pages']==20
        assert c.count('quickbasket_help',exact=True).count==a['chunks']

def test_K6_exact_chunk_and_source():
    with closing(memory_qdrant()) as c:
        emb=fake_embeddings(); build_index(c,emb)
        chunk=split_pages(load_help_pages())[0]
        r=HelpSearch(c,emb).search(chunk.page_content)
        assert r['found'] and r['results'][0]['file']==chunk.metadata['file']
        assert r['results'][0]['source']==chunk.metadata['source'] and r['results'][0]['score']>0.99
        assert len(r['results'])<=3

def test_K7_below_cutoff():
    with closing(memory_qdrant()) as c:
        emb=fake_embeddings();build_index(c,emb)
        assert HelpSearch(c,emb,min_score=0.99).search('unrelated astronomy question')=={'found':False,'results':[],'error':None}

def test_K8_unavailable():
    with closing(memory_qdrant()) as c:
        result=HelpSearch(c,fake_embeddings()).search('anything')
        assert not result['found'] and result['results']==[] and result['error']

def test_K2_800_character_boundary():
    for size in (799,800,801):
        doc=Document(page_content='x'*size,metadata={'file':'test.md','title':'Test'})
        chunks=split_pages([doc]);assert max(len(c.page_content) for c in chunks)<=800
        assert len(chunks)==(1 if size<=800 else 2)

def test_K7_equal_cutoff_is_found():
    from types import SimpleNamespace
    class Client:
        def __init__(self,score):self.score=score
        def query_points(self,*args,**kwargs):return SimpleNamespace(points=[SimpleNamespace(score=self.score,payload={'text':'test','source':'x','file':'x.md'})])
    for score,found in [(0.599,False),(0.6,True),(0.601,True)]:assert HelpSearch(Client(score),fake_embeddings(),min_score=0.6).search('test')['found']==found
