import json, sys
from fractions import Fraction
from pathlib import Path
ROOT=Path(__file__).parent

def score(task, answer):
    if not isinstance(answer,str): return False
    try: return Fraction(answer.strip()) == Fraction(task['expected'])
    except (ValueError,ZeroDivisionError): return False

def self_test(tasks):
    assert len(tasks)==12 and len({t['id'] for t in tasks})==12
    for t in tasks:
        assert score(t,t['expected'])
        assert not score(t,str(Fraction(t['expected'])+1))
        assert not score(t,'unknown')
    print('12 reference, 12 incorrect, 12 malformed answers: passed')

if __name__=='__main__':
    tasks=json.loads((ROOT/'tasks.json').read_text())
    if len(sys.argv)==1: self_test(tasks)
    else:
        answers=json.loads(Path(sys.argv[1]).read_text())
        print(json.dumps({t['id']:score(t,answers.get(t['id'])) for t in tasks},indent=2))
