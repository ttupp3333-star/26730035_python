# 파이썬 101 -128

#101. 파이썬에서 True 혹은 False를 갖는 데이터 타입은 무엇인가?
bool

#102. print(3 == 5)
False

#103. print(3 < 5)
True

#104. x = 4
#print(1 < x < 5)
True

#105. print ((3 == 3) and (4 != 3))
True

#106. 아래 코드에서 에러가 발생하는 원인에 대해 설명하라.
# print(3 => 4)
연산자가 잘못됨 >=

#107. 아래 코드의 출력 결과를 예상하라
'''if 4 < 3:
    print("Hello World")'''

조건을 충족하지 않음 출력되지 못함

#108. 아래 코드의 출력 결과를 예상하라
'''
if 4 < 3:
    print("Hello World.")
else:
    print("Hi, there.")'''
Hi, there.

#109.
'''
if True :
    print ("1")
    print ("2")
else :
    print("3")
print("4")'''
1
2
4

#110
'''
if True :
    if False:
        print("1")
        print("2")
    else:
        print("3")
else :
    print("4")
print("5")'''
3
5

#111. 사용자로부터 입력받은 문자열을 두 번 출력하라. 아래는 사용자가 "안녕하세요"를 입력한 경우의 출력 결과이다.
'''
>> 안녕하세요
안녕하세요안녕하세요'''

a = input("입력:")
print(a * 2)

#112. 사용자로부터 하나의 숫자를 입력받고, 입력 받은 숫자에 10을 더해 출력하라.
a= int(input("숫자를 입력하세요: "))
print(a+10)

#113. 사용자로부터 하나의 숫자를 입력 받고 짝수/홀수를 판별하라.
a= int(input(""))
if a%2 ==0:
    print("짝수")
else:
    print("홀수")

#114. 사용자로부터 값을 입력받은 후 해당 값에 20을 더한 값을 출력하라.단 사용자가
#입력한 값과 20을 더한 계산 값이 255를 초과하는 경우 255를 출력해야 한다.
a = input("입력값: ")
b = 20 + int(user)
if b > 255:
    print(255)
else:
    print(b)
'''115
사용자로부터 하나의 값을 입력받은 후 해당 값에 20을 뺀 값을 출력하라.
단 출력 값의 범위는 0~255이다. 예를 들어 결괏값이 0보다 작은
값이되는 경우 0을 출력하고 255보다 큰 값이 되는 경우 255를 출력해야 한다.'''    
a= int(input("입력값: "))
b= a-20
if b>255:
    print("출력값:",255)
elif b<0:
    print("출력값:", 0)
else:
    print("출력값:",b)

#116. 사용자로부터 입력 받은 시간이 정각인지 판별하라.
time = input("현재시간: ")
if time[-2:] == "00":
    print("정각 입니다.")
else:
    print("정각이 아닙니다.")

#117. 사용자로 입력받은 단어가 아래 fruit 리스트에 포함되어 있는지를 확인하라.
#포함되었다면 "정답입니다"를 아닐 경우 "오답입니다" 출력하라.
#fruit = ["사과", "포도", "홍시"]
fruit = ["사과", "포도", "홍시"]
user = input("좋아하는 과일은?")
if user in fruit:
    print("정답입니다.")
else:
    print("오답입니다.")
'''118
투자 경고 종목 리스트가 있을 때 사용자로부터 종목명을 입력 받은 후
해당 종목이 투자 경고 종목이라면 '투자 경고 종목입니다'를 아니면
"투자 경고 종목이 아닙니다."를 출력하는 프로그램을 작성하라.'''
#warn_investment_list = ["Microsoft", "Google", "Naver", "Kakao", "SAMSUNG", "LG"]
warn_investment_list = ["Microsoft", "Google", "Naver", "Kakao", "SAMSUNG", "LG"]
종목 = input("종목명: ")
if 종목 in warn_investment_list:
    print("투자 경고 종목입니다.")
else:
    print("투자 경고 종목이 아닙니다.")
'''119
아래와 같이 fruit 딕셔너리가 정의되어 있다. 사용자가 입력한 값이
딕셔너리 키 (key) 값에 포함되었다면 "정답입니다"를
아닐 경우 "오답입니다" 출력하라.'''
#fruit = {"봄" : "딸기", "여름" : "토마토", "가을" : "사과"}
fruit = {"봄" : "딸기", "여름" : "토마토", "가을" : "사과"}
user = input("제가좋아하는계절은: ")
if user in fruit:
    print("정답입니다.")
else:
    print("오답입니다.")
'''120. 
아래와 같이 fruit 딕셔너리가 정의되어 있다. 사용자가 입력한 값이 딕셔너리 값
(value)에 포함되었다면 "정답입니다"를 아닐 경우 "오답입니다" 출력하라.'''
#fruit = {"봄" : "딸기", "여름" : "토마토", "가을" : "사과"}
fruit = {"봄" : "딸기", "여름" : "토마토", "가을" : "사과"}
user = input("좋아하는 과일은?")
if user in fruit.values():
    print("정답입니다.")
else:
    print("오답입니다.")
#121. 사용자로부터 문자 한 개를 입력 받고,
#소문자일 경우 대문자로, 대문자 일 경우, 소문자로 변경해서 출력하라.

user = input("")
if user.islower():
    print(user.upper())
else:
    print(user.lower())
    
#122.
score = input("score: ")
score = int(score)
if 81 <= score <= 100:
    print("grade is A")
elif 61 <= score <= 80:
    print("grade is B")
elif 41 <= score <= 60:
    print("grade is C")
elif 21 <= score <= 40:
    print("grade is D")
else:
    print("grade is E")
    

'''
123
사용자로부터 달러, 엔, 유로, 또는 위안 금액을 입력받은 후 이를 원으로
변환하는 프로그램을 작성하라. 각 통화별 환율은 다음과 같다.
사용자는 100 달러, 1000 엔, 13 유로, 100 위안과 같이 금액과 통화명 사이에
공백을 넣어 입력한다고 가정한다.'''

환율 = {"달러": 1167, 
        "엔": 1.096, 
        "유로": 1268, 
        "위안": 171}
user = input("입력: ")
num, currency = user.split()
print(float(num) * 환율[currency], "원")

#124. 사용자로부터 세 개의 숫자를 입력 받은 후 가장 큰 숫자를 출력하라.
num1 = int(input("input number1: "))
num2 = int(input("input number2: "))
num3 = int(input("input number3: "))


if num1 >= num2 and num1 >= num3:
    print(num1)
elif num2 >= num1 and num2 >= num3:
    print(num2)
else:
    print(num3)

#125
#사용자로부터 휴대전화 번호를 입력 받고, 통신사를 출력하는 프로그램을 작성하라.
number = input("휴대전화 번호 입력: ")
num = number.split("-")[0]
if num == "011":
    com = "SKT"
elif num == "016":
    com = "KT"
elif num == "019":
    com = "LGU"
else:
    com = "알수없음"
print(f"당신은 {com} 사용자입니다.")

#126. 사용자로 부터 5자리 우편번호를 입력받고 구를 판별하라
우편번호 = input("우편번호: ")
우편번호 = 우편번호[:3]
if 우편번호 in ["010", "011", "012"]:
    print("강북구")
elif 우편번호 in ["014", "015", "016"]:
    print("도봉구")
else:
    print("노원구")

'''127
주민등록번호 뒷 자리 7자리 중 첫째 자리는 성별을 나타내는데,
1, 3은 남자 2, 4는 여자를 의미한다.
사용자로부터 13자리의 주민등록번호를 입력 받은 후 성별 (남자, 여자)를 출력하는
프로그램을 작성하라.'''
주민번호 = input("주민등록번호: ")
주민번호 = 주민번호.split("-")[1]
if 주민번호[0] == "1" or 주민번호[0] == "3":
    print("남자")
else:
    print("여자")

'''128.
주민등록번호의 뒷 자리 7자리 중 두번째와 세번째는 지역코드를 의미한다.
주민 등록 번호를 입력 받은 후 출생지가 서울인지 아닌지 판단하는 코드를 작성하라'''
주민번호 = input("주민등록번호: ")
뒷자리 = 주민번호.split("-")[1]
if 0 <= int(뒷자리[1:3]) <= 8:
    print("서울입니다.")
else:
    print("서울이 아닙니다.")

