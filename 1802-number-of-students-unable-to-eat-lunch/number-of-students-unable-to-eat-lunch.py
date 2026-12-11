class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        q = deque(students)
        attempts = 0
        i = 0
        while q and attempts < len(q):
            if sandwiches[i] == q[0]:
                q.popleft()
                i += 1
                attempts = 0
            else:
                student=q.popleft()
                q.append(student)
                attempts += 1
        return len(q)

        