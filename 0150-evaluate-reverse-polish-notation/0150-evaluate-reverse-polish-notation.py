class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st=[]
        for t in tokens:
            if t in '+-*/':
                a=st.pop()
                b=st.pop()
                if t=='+':
                    st.append(b+a)
                elif t=='-':
                    st.append(b-a)
                elif t=='*':
                    st.append(b*a)
                else:
                    st.append(int(b/a))
            else:
                st.append(int(t))
        return st[-1]