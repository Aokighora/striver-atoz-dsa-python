def main():
    s=input().strip()
    counts={}
    for ch in s:
        counts[ch]=counts.get(ch,0)+1

    q=int(input())
    for _ in range(q):
        ch=input().strip()
        print(counts.get(ch,0))

main()