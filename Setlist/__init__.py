from collections import UserList
import itertools

class Setlist(UserList):
    def __init__(self, init_list = None):
        self.data = []
        if init_list is not None:
            if isinstance(init_list, Setlist):
                self.data[:] = init_list.data[:]
            else:
                seen = []
                unique_list = [x for x in init_list if x not in seen and not seen.append(x)]
                self.data[:] = (unique_list)[:]
        
    def append(self, item):
        if not(item in self.data):
            self.data.append(item)
    
# 文字列による前方参照

def subseteq(A: 'Setlist', B: 'Setlist'):
    result = True
    for i in A:
        if not(i in B):
            result = False
            break
    return result

def equal(A:'Setlist', B:'Setlist'):
    return subseteq(A, B) and subseteq(B, A)


def subset(A:'Setlist', B:'Setlist'):
    return subseteq(A, B) and not(subseteq(B, A))


def intersection(A: 'Setlist', B: 'Setlist'):
    return Setlist([i for i in A if i in B])


def difference(A: 'Setlist', B: 'Setlist'):
    return Setlist([i for i in A if not(i in B)])
    

def direct_product(*lists):
    return Setlist(itertools.product(*lists))


def direct_sum(*lists):
    result = Setlist()
    for i in range(len(lists)):
        result += direct_product(lists[i], Setlist([i]))
    return result
    

def power(A: 'Setlist'):
    result = Setlist()
    for i in range(2**len(A)):
        io = bin(i)[2:].zfill(len(A))
        partial_set = Setlist()
        for j in range(len(A)):
            if io[j] == "1":
                partial_set.append(A[j])
            result.append(partial_set)
    if len(A) == 0:
            return Setlist(Setlist())
    else:
            return result