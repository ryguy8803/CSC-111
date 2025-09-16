from names import make_full_name, \
    extract_family_name, extract_given_name
import pytest

def test_make_full_name():
    assert make_full_name("Marie", "Toussaint") == "Toussaint; Marie"
    assert make_full_name("Olivier", "Toussaint") == "Toussaint; Olivier"
    assert make_full_name("George", "Washington") == "Washington; George"
    assert make_full_name("Martha", "Washington") == "Washington; Martha"

def test_extract_family_name():   
    assert extract_family_name(make_full_name("Marie", "Toussaint")) == "Toussaint" 
    assert extract_family_name(make_full_name("Olivier", "Toussaint")) == "Toussaint"
    assert extract_family_name(make_full_name("George", "Washington")) == "Washington"
    assert extract_family_name(make_full_name("Martha", "Washington")) == "Washington"  
    
def test_extract_given_name():
    assert extract_given_name(make_full_name("Marie", "Toussaint")) == "Marie"
    assert extract_given_name(make_full_name("Olivier", "Toussaint")) == "Olivier"
    assert extract_given_name(make_full_name("George", "Washington")) == "George"
    assert extract_given_name(make_full_name("Martha", "Washington")) == "Martha"

pytest.main(["-v", "--tb=line", "-rN", __file__])

