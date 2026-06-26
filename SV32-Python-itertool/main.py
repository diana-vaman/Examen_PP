import itertools
def file_name(s1,s2):
    counter=itertools.count(1)
    def generate_name():
        index=next(counter)
        return f"{s1}-{index}-{s2}.tmp"
    return generate_name
def main():
    s1="temp"
    s2="data"
    generate_temp=file_name(s1,s2)
    print(generate_temp())
    print(generate_temp())
    print(generate_temp())
if __name__=="__main__":
    main()