import requests
import trafilatura
import time
import random
n = int(input("please enter how many websites you wanna download\n"))
for i in range(n):
    p = str(input("please enter filename\n"))
    g = open(p,"w",encoding="utf-8")
    time.sleep(0.25)
    c = str(input("please enter the url:\n"))
    m = trafilatura.fetch_url(c)
    for j in m:
        g.write(j)
    g.close()
    time.sleep(0.25)