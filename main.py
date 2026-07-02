import internet
from ai import offlineAI as offlineAI
from ai import online as onlineAI
from informations import wiki
from maths import *
while True:
    idx=0
    suffix=""
    prefixes=""

    user=str(input("\nUser: "))
    usr=user.lower().strip()
    if usr=="":
        pass
    else:
        try:
            idx=usr.index(" ")
            suffix=usr[:idx]
            prefixes=usr[idx+1:]
        except:
            pass

        if usr=="exit":
            break
        
        if suffix=="search":
            internet.search(usr[len(suffix)+1:])
        
        elif suffix=="open":
            internet.open_website(prefixes)
        
        elif suffix=="wiki":
            wiki(prefixes)
        
        elif suffix=="calc":
            calcm(prefixes)

        elif suffix=="eq":
            eq(prefixes)

        elif suffix=="online":
            onlineAI(prefixes)

        elif suffix=="offline":
            offlineAI(prefixes)
        else:
            help()