# # my attempt only passes half test cases. move on to optimized solution'
# class Solution:
#     def gcdOfStrings(self, str1: str, str2: str) -> str:
#         idx1 = 0
#         idx2 = 1
#         largestSubstr = ""
#         # loop increasing window size
#         while idx2 <= min(len(str1), len(str2)):
#             # check substring equivalency between strings
#             if (str1[idx1:idx2] != str2[idx1:idx2]):
#                 break
#             # check string divisible by substring size with remainder 0
#             if (idx2 > 0):
#                 if ( len(str1) % (idx2-idx1)!= 0 or len(str2) % (idx2-idx1)!= 0 ):
#                     break
        
#             windowSize = idx2-idx1
#             tempidx1 = idx1
#             tempidx2 = idx2
#             subStr = str1[idx1:idx2]
#             flag = False
#             #slide fixed size window iteratively
#             while (tempidx2 < len(str1) and tempidx2 < len(str2)):
#                 tempidx1 += windowSize
#                 tempidx2 += windowSize
#                 if(str1[tempidx1:tempidx2] != subStr or str2[tempidx1:tempidx2] != subStr):
#                     flag = True
#                     break
#             # if no flag was thrown indicating the sliding window terminated prematurely, then
#             # successful substring found, so update largestsubstr
#             if (flag == False): 
#                 largestSubstr = subStr
#             #increment window size in outer loop
#             idx2+=1
                
#         return largestSubstr 

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # Check if concatenated strings are equal or not, if not return ""
        if str1 + str2 != str2 + str1:
            return ""
        # If strings are equal than return the substring from 0 to gcd of size(str1), size(str2)
        from math import gcd
        return str1[:gcd(len(str1), len(str2))]
    # internally this is the euclidian algo.
    # def gcd(a, b):
    # while b != 0:
    #     a, b = b, a % b
    # return a
    # flip flop a and b until % of 0 found, meaning the gcd of the larger number was found, 
    # and so return the found divisor