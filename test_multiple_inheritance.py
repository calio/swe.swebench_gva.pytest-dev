import pytest

@pytest.mark.foo
class Foo:
    pass

@pytest.mark.bar
class Bar:
    pass

class TestBoth(Foo, Bar):
    def test_method(self):
        pass

if __name__ == "__main__":
    pytest.main([__file__, "-v"])
