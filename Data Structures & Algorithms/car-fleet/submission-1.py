class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position,speed),reverse = True)
        st=[]
        for p,s in cars:
            t_t = (target - p)/s
            if not st or t_t >st[-1]:
                st.append(t_t)
        return len(st)