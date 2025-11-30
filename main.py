def subarray(a,n,sum1):
    for i in range(n):
        csum=a[i]
        j=i+1
        while j<=n:
            if csum==sum1:
                print("sum founded between indexes",i,"and",j-1)

                return 1
            if csum>sum1 or j==n:
                break

            csum=csum+a[j]
            j+=1
    print("no subarray found")
    return 0

a=[15,2,4,8,9,5,10,23]
n=len(a)
sum1=23
subarray(a,n,sum1)