import os.path

input="seo.in"
output="seo.out"
if not os.path.isfile(input):
    print("File does not exist.")
else:

    title='<meta name="title" content='
    keywords='<meta name="keywords" content='
    desc='<meta name="description" content='
    canon='<link rel="canonical" href='
    twitter='<meta name="twitter:site" content='

    with open(input) as fin:
        content = fin.read().splitlines()

    for line in content:
        if (line.find(title))!=-1 or (line.find(keywords))!=-1 or (line.find(desc))!=-1 or (line.find(twitter))!=-1:
            line=line[1:] #make this smarter
            line=line.replace('<meta name="', "")
            line=line.replace('" content="', ":\n")
            line=line.replace('"/>', "\n")
            print (line)
            with open(output, "a") as fout:
                print (line, file=fout)

        elif (line.find(canon))!=-1:
            line=line[1:]
            line=line.replace('<link rel="', "")
            line=line.replace('" href="', ":\n")
            line=line.replace('"/>', "\n")
            print (line)
            with open(output, "a") as fout:
                print (line, file=fout)




print("All done.")
