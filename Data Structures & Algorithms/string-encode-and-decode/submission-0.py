class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for word in strs:
            prefix = str(len(word)) + "#"
            encoded += prefix
            encoded += word
        
        return encoded

    def decode(self, s: str) -> List[str]:
        # Maintain a boolean to decide if we are looking for a length or iterating the string
        # Init as False since the encoded string will start with 
        # length + delimeter instead of the original string
        is_iter = False
        cur_len_str = ""
        cur_len = 0
        decoded = []
        i = 0
        while i < len(s):
            if not is_iter:
                # Getting length of string
                if s[i].isdigit():
                    cur_len_str += s[i]

                # Find the delimeter (#)
                elif s[i] == "#":
                    cur_len = int(cur_len_str) if cur_len_str != "" else 0
                    cur_len_str = ""
                    is_iter = True
                i += 1
            else:
                word = s[i:i + cur_len] if cur_len > 0 else ""
                decoded.append(word)
                i += cur_len
                cur_len = 0
                is_iter = False
        
        if is_iter:
            decoded.append("")

        return decoded
