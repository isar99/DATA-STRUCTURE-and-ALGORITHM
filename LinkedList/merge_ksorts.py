
class Solution:
    def mergeKLists(self, lists):
        if not lists:
            return None

        while len(lists) > 1:
            mergedLists = []

            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i + 1] if i + 1 < len(lists) else None

                mergedLists.append(self.mergeLists(list1, list2))

            lists = mergedLists

        return lists[0]

    def mergeLists(self, l1, l2):
        dummy = ListNode()
        current = dummy

        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next

            current = current.next

        if l1:
            current.next = l1

        if l2:
            current.next = l2

        return dummy.next
