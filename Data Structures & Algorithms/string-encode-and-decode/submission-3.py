class Solution:

    def encode(self, strs: List[str]) -> str:

        if not strs:
            return ""

        sizes, result = [], []


        for sr in strs:
            sizes.append(len(sr))


        for sz in sizes:
            result.append(str(sz))
            result.append(",")
        result.append("#")


        result.extend(strs)

        return "".join(result)


    def decode(self, s: str) -> List[str]:
        if not s:
            return []

        sizes, result, i = [], [], 0


        while s[i] != "#":
            j = i


            while s[j] != ",":
                j += 1

            sizes.append(int(s[i:j]))

            i = j + 1

        i += 1

        for sz in sizes:
            result.append(s[i: i + sz])
            i += sz
        return result



