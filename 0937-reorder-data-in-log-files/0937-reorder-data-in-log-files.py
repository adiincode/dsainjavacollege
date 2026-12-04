from typing import List

class Solution:
    def reorderLogFiles(self, logs: List[str]) -> List[str]:
        def sort_key(log):
            identifier, content = log.split(" ", 1)

            if content[0].isdigit():
                return (1,)

            return (0, content, identifier)

        return sorted(logs, key=sort_key)