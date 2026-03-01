def read_and_write():
    res = []
    flag = True
    with open('ds.csv', 'r', encoding='utf-8') as f_in:
        content = f_in.read()
    for char in content:
        if char == '"':
            flag = not flag
            res.append(char)
        elif char == ',' and flag == True:
            res.append('\t')
        else:
            res.append(char)

    with open('ds.tsv', 'w', encoding='utf-8') as f_out:        
        f_out.write("".join(res))            

if __name__ == "__main__":
    read_and_write()
