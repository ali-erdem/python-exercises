def flatten(lst):
       result = []
       for eleman in lst:
           if isinstance(eleman, list):
               result.extend(flatten(eleman))
           else:
               result.append(eleman)
       return result


   def nested_reverse(lst):
       result = []
       for eleman in reversed(lst):
           if isinstance(eleman, list):
               result.append(nested_reverse(eleman))
           else:
               result.append(eleman)
       return result


   if __name__ == '__main__':
       # Test 1
       input1 = [[1, 'a', ['cat'], 2], [[[3]], 'dog'], 4, 5]
       print(flatten(input1))

       # Test 2
       input2 = [[1, 2], [3, 4], [5, 6, 7]]
       print(nested_reverse(input2))
