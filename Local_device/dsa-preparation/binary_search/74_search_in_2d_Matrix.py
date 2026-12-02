

""""
Solution : 

find m and n value assign left = 0 and right= end value
run while lopp until it fails left<right condition
get mid value by divide and modulo method
simple if mid_value ==target return true
check left side if the mid value is greater than target
check right side if the mid value is lesser than target

"""
def search_in_2d_matrix(nums,target):
    left=0
    m=len(matrix)
    n=len(matrix[0])
    right=(m*n)-1
    # print (m,n,left,right)

    while left<=right :
        
        mid=(left+right)//2
        mid_value=matrix[int(mid/n)][mid%n]   # mid=5 n=4 so row=5/4=1 column=5%4=1 => (1,1)=11
        # print(f"M : {m}, N : {n}, Left : {left}, Right : {right} , Mid : {mid}")
        # print(f"mid_value : {mid_value}")
        # print(m/n)
        # print(m%n)
        # print(mid_value)
        # break

        if mid_value==target:
            return True
        elif mid_value>=target :
            right=mid-1
        # elif mid_value<=target and matrix[right][right]>=target:
        else:
            left=mid+1
        # print(f"M : {m}, N : {n}, Left : {left}, Right : {right} , Mid : {mid}")
    return False


matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
# matrix=[[1],[3],[5],[7]]
# matrix=[[1,3,5],[7,9,11]]
target = 16


print(search_in_2d_matrix(matrix,target))