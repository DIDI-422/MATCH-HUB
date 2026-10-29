from django.shortcuts import render,redirect
from django.db import connection
import secrets
import string

# git test를 할거임
# 아래 폴더에 커밋

# 노트북 >> 학원 데스크탑 pull
# pull 다시 해보기
# pull 다시 해보기2

# pull test3

# pull test4 >> 성공

# def ad_login(request):
#     return render(request,'match/00_admin_login.html')

# 첫 화면
def home(request):
    return render(request,'match/01_home.html')

# 신청서 작성란
def insert_form(request):
    return render(request,'match/03_form.html')

# DB에 데이터 넣는 함수
def insert(request):
    # POST 방식으로 보낸 입력값일 때
    if request.method=="POST":
        # chars라는 변수에 영어대문자,숫자 전체를 넣음
        chars = string.ascii_uppercase + string.digits
        # confirmation_code라는 변수에
        confirmation_code = ''.join(
            # join으로 결과값을 ''을 사이에 넣어서 잇기
            secrets.choice(chars) for _ in range(6)
            # secrets:보안용 랜덤을 만듬
            # .choice(chars): chars 안에서 문자 하나를 랜덤하게 선택
            # for _ in range(6): _라는 변수로 랜덤선택작업을 6번 반복
        )
        # 사용자가 보낸 요청(request)에서
        # → POST 데이터를 찾아가고
        # → 그 POST 데이터에서 team이라는 값을 가져와서
        # → team이라는 변수에 넣어라.
        team=request.POST.get("team")
        name=request.POST.get("name")
        phone=request.POST.get("phone")
        age_group=request.POST.get("age_group")
        gender=request.POST.get("gender")
        belt=request.POST.get("belt")
        weight_class=request.POST.get("weight_class")
        # " team, name, age_group, gender, belt, weight_class "

        # sql="""sql 명령문을 여러줄로 입력"""
        sql="""
            insert into participants(
            confirmation_code,
            team,
            name,
            phone,
            age_group,
            gender,
            belt,
            weight_class)
            values(%s, %s, %s, %s, %s, %s, %s, %s)
        """
        # with: 커서를 사용하고 작업이 끝나면 종료
        # cursor: 파이썬에서 만든 sql명령문을 DB에 전달
        with connection.cursor() as cursor:
            # .execute: 커서가 전달한 sql명령문을 db에서 실행
            cursor.execute(
                sql,[
                    confirmation_code,
                    team,
                    name,
                    phone,
                    age_group,
                    gender,
                    belt,
                    weight_class])
        # return 실행
        # 지정한 HTML을 보여주고, 파이썬에서 만든 데이터를 HTML에 전달
        # 파이썬이 생성한 값: {"HTML에서 사용할 이름": 파이썬 변수}
        return render(request,"match/04_success.html",{"confirmation_code":confirmation_code})   
    return redirect("match:insert_form")

# 전체 데이터를 읽어오기 위해
# DB에서 데이터 가져오는 함수
def _fetch_all(sql,params=None):
    with connection.cursor() as cursor:
        cursor.execute(sql, params or [])
        # description: SELECT문으로 조회한 결과의 컬럼정보를 알려줌(실제 데이터가 아님)
        # DB 조회 결과의 컬럼정보에서 컬럼 이름(각 정보의 0번째 값)을 가져옴
        # col이라는 변수에 .description로 읽어온 컬럼정보를 하나씩 넣고
        # → 그 중 0번째 컬럼(컬럼 이름)을 columns라는 변수에 넣음
        columns = [col[0] for col in cursor.description]
        # 딕셔너리로 만들어 줌
        # fetchall():조회 결과를 전부 가져옴
        # zip():두 데이터를 같은 순서끼리 서로 짝지어줌
        # dict():딕셔너리로 만들어줌
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

# DB에서 데이터 하나를 가져오는 함수
def _fetch_one(sql, params=None):
    # rows라는 변수에 _fetch_all()을 이용한 데이터를 담음
    # _fetch_all(sql, params) 의 매개변수는 _fetch_one()에서 받아오는 매개변수
    rows = _fetch_all(sql, params)
    # rows[0]: 개인코드(params)로 조회한 결과 목록에서 첫 번째 데이터
    return rows[0] if rows else None

# list
# _fetch_all() 함수를 이용해서 전체 참가자 목록을 만들기 위한 함수
def all_players(request):
    # players라는 변수에 _fetch_all()를 불러와서 사용
    # _fetch_all() 매개변수 sql 명령문 넣어주기
    players = _fetch_all(
        """select
            name,
            age_group,
            gender,
            team,
            belt,
            weight_class
            from participants
            order by gender, belt, weight_class, name asc
        """
    )
    # list.hmtl을 보여주고,함수 안 players의 데이터값을 html의 players를 찾아서 전달    
    return render(request, "match/02_list.html", {"players": players})

# 검색창에 입력한 개인코드가 search를 거쳐서 detail로 넘어감
# 개인코드가 존재하면 detail로, 다른 경우는 search의 if문으로
def search(request):
    confirmation_code = request.POST.get("confirmation_code")

    if not confirmation_code:
            return redirect("match:all_players")

    players=_fetch_one(
        "select confirmation_code from participants where confirmation_code=%s",[confirmation_code]
    )

    if players is None:
            return render(request, "match/02_list.html", {
                "error": "존재하지 않는 개인코드입니다."})

    # 이름이 detail인 url,<str:confirmation_code>에 들어갈 데이터
    return redirect("match:detail",confirmation_code=confirmation_code)

def detail(request,confirmation_code):
    players=_fetch_one(
        """select
            confirmation_code,
            name,
            age_group,
            gender,
            phone,
            team,
            belt,
            weight_class,
            payment_status,
            created_at,
            updated_at 
            from participants where confirmation_code=%s""",[confirmation_code]
    )
    return render(request, "match/05_detail.html",{"players": players})

def edit_form(request,confirmation_code):
    players=_fetch_one(
       "select confirmation_code,name,age_group,gender,phone,team,belt,weight_class "
       "from participants where confirmation_code=%s",[confirmation_code]
        )
    return render(request, "match/06_edit.html", {"players": players})

def update(request,confirmation_code):
    if request.method == "POST":
        team=request.POST.get("team")
        name=request.POST.get("name")
        phone=request.POST.get("phone")
        age_group=request.POST.get("age_group")
        gender=request.POST.get("gender")
        belt=request.POST.get("belt")
        weight_class=request.POST.get("weight_class")

        sql="""
            update participants
            set team=%s, name=%s, phone=%s, age_group=%s, gender=%s, belt=%s, weight_class=%s
            where confirmation_code=%s
        """
        with connection.cursor() as cursor:
            cursor.execute(sql,[team,name,phone,age_group,gender,belt,weight_class,confirmation_code])

    return redirect("match:detail",confirmation_code=confirmation_code)

def delete(request,confirmation_code):
    if request.method=="POST":
        with connection.cursor() as cursor:
            cursor.execute("delete from participants where confirmation_code=%s",[confirmation_code])
    return redirect("match:all_players")