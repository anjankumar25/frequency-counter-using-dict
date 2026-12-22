a="programming"
b={

}
for i in a:
    c=0
    for j in a:
        if i == j:
             c=c+1
    if i not in b:
            b[i]=c
print(b)

