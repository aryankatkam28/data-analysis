import datetime
class hello:
    def __init__(self,first_name,last_name,color,by):
        self.first_name=first_name
        self.last_name=last_name
        self.color=color
        self.by=by
    def get_age(self):
        now=datetime.datetime.now()
        return now.year-self.by
    def __lt__(self,other):
        self_get_age=self.get_age()
        others_get_age=other.get_age()
        return self_get_age<others_get_age
hey=hello("ak","k","brown",2000)
gu=hello("wdn","dwn","white",2002)
print(hey<gu)