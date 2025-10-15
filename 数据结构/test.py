from  DoubleLinkTable import DoubleLinkTable

if __name__ == "__main__":
    ll = DoubleLinkTable()
    ll.add_front(3)
    ll.add_back(4)
    ll.add_front(5)

    # ll.remove_last()
    # ll.remove_first()

    one = ll._front.back
    two = ll._back
    ll.insert_after(one, 6)
    ll.insert_before(two,10)
    ll.insert_at(2,10)
    ll.insert_at(5,20)
    # ll.contains(9)


    print(ll.__len__())
    print(ll.contains(4))
    for item in ll:
        print(f'{item} -> ', end='')



