    # 1

def majority_element(nums: list):
    if len(nums) == 0:
        return -1
    eng_kop = nums[0]
    for son in nums:
        if nums.count(son) > nums.count(eng_kop):
            eng_kop = son
    return eng_kop

# nums = [2, 2, 1, 1, 1, 2, 2]
# print(majority_element(nums))

    # 2


def search_by_genre(cinema: list, genre: str) -> list:
    natija = []
    for film in cinema:
        if film["genre"] == genre:
            natija.append(film)
    return natija

# cinema = [
#     {"title": "Avatar", "genre": "Fantastika", "price": 40000},
#     {"title": "Sherlock", "genre": "Detektiv", "price": 30000},
#     {"title": "Oq yo‘l", "genre": "Drama", "price": 25000},
#     {"title": "Dune", "genre": "Fantastika", "price": 35000}
# ]
# print(search_by_genre(cinema, "Fantastika"))

    # 3

def merge_unique_ids(active: list, new: list):
    natija = []
    for id in active + new:
        if id not in natija:
            natija.append(id)
    return natija

# active = ['U1001', 'U1002', 'U1003', 'U1004', 'U1001']
# new = ['U1003', 'U1005', 'U1006', 'U1002', 'U1007']
# print(merge_unique_ids(active, new))

    # 4

def sorted_by_price(products: list) -> list:
    return sorted(products, key=lambda x: int(x[1]), reverse=True)

# products = [
#     ('Olma', '12000', '50'),
#     ('Banan', '8000', '100'),
#     ('Gilos', '15000', '70'),
#     ('Apelsin', '9000', '80'),
#     ('Anor', '30000', '20'),
#     ('Uzum', '20000', '40'),
#     ('Tarvuz', '25000', '15'),
#     ('Shaftoli', '18000', '60'),
#     ('Qovun', '40000', '25'),
#     ('Qulupnay', '35000', '10')
# ]
# print(sorted_by_price(products))

    # 5

# def are_numbers_ascending(text: str):
#     ss=[]
#     son=[]
#     ss=text.split(" ")
#     for b in ss:
#         if b.isdigit():
#             son.append(int(b))
#     if son==sorted(son):
#         return True
#     else:
#         return False
    
# osish="1 qutida 5 ta yashil, 9 ta qizil, 12 ta sariq top bor edi"
# # aralash="26 oquvchidan 3 tasi 5 baxo oldi"

# print(are_numbers_ascending(osish))
# print(are_numbers_ascending(aralash))

# Ikkita ozgaruvchi qoyganman ikalasidayam ishlatib koring

