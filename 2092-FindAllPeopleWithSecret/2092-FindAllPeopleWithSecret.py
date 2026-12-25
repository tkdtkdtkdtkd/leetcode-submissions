# Last updated: 12/25/2026, 4:06:18 PM
class Solution:
    def findAllPeople(self, n: int, meetings: list[list[int]], firstPerson: int) -> list[int]:
        by_time=defaultdict(list)
        knows={0,firstPerson}
        for x,y,t in meetings:
            by_time[t].append([x,y])
        for t in sorted(by_time):
            graph=defaultdict(list)
            seen=set()
            q=deque()
            for x,y in by_time[t]:
                graph[x].append(y)
                graph[y].append(x)
                if x in knows and x not in seen:
                    seen.add(x)
                    q.append(x)
                if y in knows and y not in seen:
                    seen.add(y)
                    q.append(y)
            while q:
                person=q.popleft()
                knows.add(person)
                for nei in graph[person]:
                    if nei not in seen:
                        seen.add(nei)
                        q.append(nei)
        return list(knows)