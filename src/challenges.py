"""Week 3 Homework — The Royal Rail Ledger."""

from __future__ import annotations


class SLLNode:
    def __init__(self, value: int, next: "SLLNode | None" = None) -> None:
        self.value = value
        self.next = next


class SinglyLinkedList:
    def __init__(self) -> None:
        self.head: SLLNode | None = None


class DLLNode:
    def __init__(
        self,
        value: int,
        prev: "DLLNode | None" = None,
        next: "DLLNode | None" = None,
    ) -> None:
        self.value = value
        self.prev = prev
        self.next = next


class DoublyLinkedList:
    def __init__(self) -> None:
        self.head: DLLNode | None = None
        self.tail: DLLNode | None = None


def build_sll_from_list(values: list[int]) -> SinglyLinkedList:
    linked_list = SinglyLinkedList()

    if not values:
        return linked_list

    linked_list.head = SLLNode(values[0])
    current = linked_list.head

    for value in values[1:]:
        current.next = SLLNode(value)
        current = current.next

    return linked_list


def sll_to_list(sll: SinglyLinkedList) -> list[int]:
    result: list[int] = []
    current = sll.head

    while current is not None:
        result.append(current.value)
        current = current.next

    return result


def find_first_repeat_sll(sll: SinglyLinkedList) -> int | None:
    seen_values: set[int] = set()
    current = sll.head

    while current is not None:
        if current.value in seen_values:
            return current.value

        seen_values.add(current.value)
        current = current.next

    return None


def remove_all_from_dll(dll: DoublyLinkedList, target: int) -> None:
    current = dll.head

    while current is not None:
        next_node = current.next

        if current.value == target:

            if current.prev is not None:
                current.prev.next = current.next
            else:
                dll.head = current.next

            if current.next is not None:
                current.next.prev = current.prev
            else:
                dll.tail = current.prev

        current = next_node


def is_train_palindrome(dll: DoublyLinkedList) -> bool:
    left = dll.head
    right = dll.tail

    while (
        left is not None
        and right is not None
        and left != right
        and left.prev != right
    ):
        if left.value != right.value:
            return False

        left = left.next
        right = right.prev

    return True