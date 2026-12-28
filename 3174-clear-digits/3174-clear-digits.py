class Solution:
    def clearDigits(self, s: str) -> str:
        st=[]
        for i in s:
            ch=i
            if  ch.isdigit():
                st.pop()
            if not ch.isdigit():
                st.append(ch)
        return "".join(st)
        
            