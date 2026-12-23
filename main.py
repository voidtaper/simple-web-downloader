import requests
import trafilatura
import time
import random
n = int(input("please enter how many websites you wanna download\n"))
his = open("history.txt","a",encoding="utf-8")
for i in range(n):
    p = str(input("please enter filename (if no extension is given .html will be used as default)\n"))
    if "." not in p:
        p = p+".html"
    time.sleep(0.25)
    c = str(input("please enter the url:\n"))
    if trafilatura.fetch_response(c):
        m = trafilatura.fetch_url(c)
        g = open(p,"w",encoding="utf-8")
        g.write(m)
        his.write(f"successful write of {c} \n")
        g.close()
    else:
        print("there is nothing inside the given url ;-;")
        his.write(f"unsuccessful write of {c} \n")
    time.sleep(0.25)
his.close()
