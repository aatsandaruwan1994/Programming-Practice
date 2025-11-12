from pandas.core.nanops import bottleneck_switch


class Top:
    def m_top(self):
        prnt("Top class")
        
        
class Middle(Top):
    def m_middle(self):
    print("Middle class")
    
class Bottom(Middle):
    def m_bottom(self):
        print("bottom class")
        
bottom = Bottom()
bottom.m_bottom()
bottom.m_middle()
bottom.m_top()
