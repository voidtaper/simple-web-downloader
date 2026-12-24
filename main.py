import requests
import trafilatura
import random
import time
def downloader():
    n = int(input("please enter how many websites you wanna download\n"))
    his = open("history.txt","a",encoding="utf-8")
    for i in range(n):
        p = str(input("please enter filename (if no extension is given .html will be used as default)\n"))
        if "." not in p:
            p = p+".html"
        c = str(input("please enter the url:\n"))
        l = time.time()
        m = trafilatura.fetch_url(c)
        if m:
            g = open(p,"w",encoding="utf-8")
            g.write(m)
            his.write(f"successful write of {c} \n")
            g.close()
        else:
            print("there is nothing inside the given url ;-;")
            his.write(f"unsuccessful write of {c} \n")
        b = time.time()
        print("time composed",b-l ,"s")
    his.close()
def history():
    try:
        n = open("history.txt","r")
        for i in n:
            print(i)
        n.close()
    except Exception as e:
        print(e)

while True:
    n = str(input("Do you wanna check status of the downloaded files or Do you wanna download more files (Y to view history/ N to download more pages) or any other key to exit"))
    if n=="Y" or n=="y":
        history()
    elif n=="N" or n=="n":
        downloader()
    else:
        break
