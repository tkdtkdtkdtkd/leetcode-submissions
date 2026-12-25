class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        counter={}
        counter[0]=students.count(0)
        counter[1]=students.count(1)
        i,j=0,0
        while i<len(sandwiches) and j<len(students) and counter[sandwiches[i]]:
            if sandwiches[i]==students[j]:
                counter[students[j]]-=1
                i+=1
                j+=1
            else:
                students.append(students[j])
                j+=1
        if counter[0]==0:
            return counter[1]
        else:
             return counter[0]