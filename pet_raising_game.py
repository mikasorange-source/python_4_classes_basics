from pet_individual import PetIndividual

while True:
    choice1 = int(input('1. ねこ/2. 犬/3. うさぎの中から育てるペットの種類を選んで数字を' \
    '入力してください'))
    if choice1 == 1:
        kind1 = 'ねこ'
        break
    elif choice1 == 2:
        kind1 = '犬'
        break
    elif choice1 == 3:
        kind1 = 'うさぎ'
        break
    else:
        print('1~3を入力してください')

pet_individual1 = PetIndividual('original name', kind1, 0, 0, 0)

chosen_name1 = input('ペットにつける名前を入力してください：')
pet_individual1.name = chosen_name1

print('名前：' + pet_individual1.name + '、種類：' + pet_individual1.kind)
pet_individual1.show_status()

while True:
    care_and_other = int(input('1. ごはんをあげる/2. 遊ぶ/3. 寝かせる/4. ペットをもう一匹お迎えする の中からお世話を選んで数字を入力してください：'))
    if care_and_other == 1:
        pet_individual1.feed()
        pet_individual1.show_status()
    elif care_and_other == 2:
        pet_individual1.play()
        pet_individual1.show_status()
    elif care_and_other == 3:
        pet_individual1.sleep()
        pet_individual1.show_status()
    elif care_and_other == 4:
        break
    else:
        print('1~3を入力してください')

while True:
    choice2 = int(input('1. ねこ/2. 犬/3. うさぎの中から育てるペットの種類を選んで数字を' \
    '入力してください'))
    if choice2 == 1:
        kind2 = 'ねこ'
        break
    elif choice2 == 2:
        kind2 = '犬'
        break
    elif choice2 == 3:
        kind2 = 'うさぎ'
        break
    else:
        print('1~3を入力してください')

pet_individual2 = PetIndividual('original name', kind2, 0, 0, 0)

chosen_name2 = input('ペットにつける名前を入力してください：')
pet_individual2.name = chosen_name2

print('名前：' + pet_individual2.name + '、種類：' + pet_individual2.kind)
pet_individual2.show_status()

while True:
    which = int(input('1. ' + pet_individual1.name + 'と' + '2. ' 
                      + pet_individual2.name 
                      + 'どちらをお世話しますか？数字を入力してください：'))
    if which == 1:
        while True:
            care_and_other = int(input('1. ごはんをあげる/2. 遊ぶ/3. 寝かせるの中からお世話を選んで数字を入力してください：'))
            if care_and_other == 1:
                pet_individual1.feed()
                pet_individual1.show_status()
                break
            elif care_and_other == 2:
                pet_individual1.play()
                pet_individual1.show_status()
                break
            elif care_and_other == 3:
                pet_individual1.sleep()
                pet_individual1.show_status()
                break
            else:
                print('1~3を入力してください')
    elif which == 2:
        while True:
            care_and_other = int(input('1. ごはんをあげる/2. 遊ぶ/3. 寝かせるの中からお世話を選んで数字を入力してください：'))
            if care_and_other == 1:
                pet_individual2.feed()
                pet_individual2.show_status()
                break
            elif care_and_other == 2:
                pet_individual2.play()
                pet_individual2.show_status()
                break
            elif care_and_other == 3:
                pet_individual2.sleep()
                pet_individual2.show_status()
                break
            else:
                print('1~3を入力してください')
    else:
        print('1,2を入力してください')
