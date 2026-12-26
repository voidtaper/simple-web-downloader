import requests
import trafilatura
import random
import time
import os
def downloader():
    his = open("history.txt","a",encoding="utf-8")
    if not os.path.exists("File_Downloads"):
        os.mkdir("File_Downloads")
    try:
        n = int(input("please enter how many websites you wanna download\n"))
        for i in range(n):
            p = str(input("please enter filename (if no extension is given .html will be used as default)\n"))
            p = "File_Downloads/"+p
            if "." not in p:
                p = p+".html"
            if os.path.exists(p):
                a = str(input("file name already detected do you wanna continue(Y/N)"))
                if a.lower()=="y":
                    pass
                elif a.lower()=="n":
                    continue
                else:
                    print("invalid option skipping the file download")
                    continue
            c = str(input("please enter the url:\n"))
            l = time.perf_counter()
            m = trafilatura.fetch_url(c)
            if m:
                g = open(p,"w",encoding="utf-8")
                g.write(m)
                his.write(f"successful write of entire website {c} \n")
                g.close()
            else:
                print("there is nothing inside the given url ;-;")
                his.write(f"unsuccessful write of {c} \n")
            b = time.perf_counter()
            print("time elapsed",b-l ,"s")
        his.close()
    except Exception as e:
        print(e)
def history():
    try:
        l = time.perf_counter()
        n = open("history.txt","r")
        for i in n:
            print(i)
        n.close()
    except Exception as e:
        print(e)
    b = time.perf_counter()
    print("time elapsed",b-l) 
def simplified():
    try:
        n = int(input("please enter how many websites you wanna download\n"))
        if not os.path.exists("File_Downloads"):
            os.mkdir("File_Downloads")
        his = open("history.txt","a",encoding="utf-8")
        for i in range(n):
            p = str(input("please enter filename (if no extension is given .txt will be used as default)\n"))
            p = "File_Downloads/"+p
            if "." not in p:
                p = p+".txt"
            if os.path.exists(p):
                a = str(input("file name already detected do you wanna continue(Y/N)"))
                if a.lower()=="y":
                    pass
                elif a.lower()=="n":
                    continue
                else:
                    print("invalid option skipping the file download")
                    continue
            c = str(input("please enter the url:\n"))
            l = time.perf_counter()
            m = trafilatura.fetch_url(c)
            if m:
                m = trafilatura.html2txt(m)
                if m:
                    g = open(p,"w",encoding="utf-8")
                    g.write(m)
                    his.write(f"successful write of simplified website {c} \n")
                    g.close()
                else:
                    print("there is nothing inside the given url ;-;")
                    his.write(f"unsuccessful write of {c} \n")
            else:
                print("there is nothing inside the given url ;-;")
                his.write(f"unsuccessful write of {c} \n")
            b = time.perf_counter()
            print("time elapsed",b-l ,"s")
        his.close()
    except Exception as e:
        print(e)
while True:
    n = str(input("Press D to download , H to view history , Q or any other key to quit"))
    if n.lower()=="h":
        history()
    elif n.lower()=="d":
        n=str(input("only simplified text or entire website (Y for only text/N for entire website)"))
        if n.lower()=="y":
            simplified()
        else:
            downloader()
    else:
        break
