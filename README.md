# 🥋 MATCH HUB

스포츠 대회 참가 신청을 받고, 발급된 확인 코드로 신청 내역을 조회·수정·취소할 수 있는 웹 서비스입니다.

> 스포츠 대회 참가 신청부터 확인 코드 발급, 신청 내역 조회·수정·취소까지 한곳에서 처리할 수 있도록 만든 개인 프로젝트입니다.

## ✨ 프로젝트 개요

| 항목 | 내용 |
| --- | --- |
| 프로젝트 | MATCH HUB |
| 유형 | 스포츠 대회 참가 신청 및 참가자 관리 |
| 개발 형태 | 개인 프로젝트 |
| 핵심 기능 | 참가 신청, 확인 코드 발급, 참가자 목록, 신청 조회·수정·취소 |
| 기술 | Python, Django, MySQL, Django Templates, HTML, CSS |

## 🧭 서비스 소개

대회 참가자는 소속 팀·체육관과 이름, 연락처, 연령부, 성별, 벨트, 체급을 입력해 신청합니다. 접수가 끝나면 발급된 개인 확인 코드로 신청 내역을 다시 열어 정보를 수정하거나 신청을 취소할 수 있습니다.

참가자 목록에서는 팀과 출전 정보를 확인할 수 있습니다. 시연 화면은 주짓수 대회 예시인 **FANTASIA BJJ**를 사용했으며, 이름과 연락처는 데모 데이터입니다.

## 🖼️ 대표 화면

아래 이미지는 로컬에서 실행 중인 서비스를 직접 캡처한 화면입니다. 화면에 내용은 프로젝트의 데모 데이터입니다.

<table>
  <tbody>
    <tr>
      <td colspan="2">
        <p><strong>홈</strong></p>
        <img src="docs/images/home.png" alt="참가 신청과 신청 조회로 이동하는 홈 화면" width="100%" />
      </td>
    </tr>
    <tr>
      <td width="50%" valign="top">
        <p><strong>참가 신청</strong></p>
        <img src="docs/images/registration.png" alt="참가자 정보와 출전 부문을 입력하는 화면" width="100%" />
      </td>
      <td width="50%" valign="top">
        <p><strong>신청 완료 · 확인 코드</strong></p>
        <img src="docs/images/confirmation.png" alt="신청 완료 후 개인 확인 코드를 보여주는 화면" width="100%" />
      </td>
    </tr>
    <tr>
      <td colspan="2">
        <p><strong>참가자 목록 · 코드 검색</strong></p>
        <img src="docs/images/participants.png" alt="참가자 목록과 확인 코드 검색창이 있는 화면" width="100%" />
      </td>
    </tr>
    <tr>
      <td width="50%" valign="top">
        <p><strong>신청 상세</strong></p>
        <img src="docs/images/participant-detail.png" alt="신청 내용과 정보 수정 및 신청 취소 버튼을 보여주는 화면" width="100%" />
      </td>
      <td width="50%" valign="top">
        <p><strong>신청 정보 수정</strong></p>
        <img src="docs/images/participant-edit.png" alt="기존 신청 정보가 채워진 수정 화면" width="100%" />
      </td>
    </tr>
  </tbody>
</table>

## 🧩 주요 기능

| 영역 | 주요 기능 |
| --- | --- |
| 참가 신청 | 참가자와 출전 부문 정보를 입력해 신청을 등록 |
| 확인 코드 | 영문 대문자와 숫자로 만든 6자리 코드를 신청 완료 화면에 표시 |
| 참가자 목록 | 이름, 팀, 연령부, 성별, 벨트, 체급을 목록으로 조회 |
| 신청 조회 | 확인 코드가 일치하면 상세 화면을 열고 일치하는 신청이 없으면 안내 문구를 표시 |
| 정보 수정 | 기존 신청 정보를 불러와 수정하고 저장 후 상세 화면 복귀 |
| 신청 취소 | 확인 창을 거쳐 신청을 삭제하고 참가자 목록으로 복 |

## 🔄 참가 신청 흐름

| 단계 | 화면과 처리 |
| --- | --- |
| 1. 신청 | 신청 폼에서 참가자와 출전 정보를 입력 |
| 2. 접수 | 신청을 저장하고 완료 화면에 개인 확인 랜덤코드를 표시 |
| 3. 조회 | 참가자 목록에서 확인 코드를 입력해 신청 상세 확인 |
| 4. 관리 | 상세 화면에서 신청 정보를 수정하거나 신청을 취소 |

## 🛠️ 기술 구성

| 구분 | 기술 |
| --- | --- |
| 서버 | Python, Django |
| 화면 | Django Templates, HTML, CSS |
| 데이터베이스 | MySQL |
| 데이터 처리 | Django DB 커서로 SQL 실행 |

## 🔍 구현 포인트

- **확인 코드로 신청 식별** · 등록할 때 생성한 코드를 신청과 함께 저장하고 상세 조회·수정·취소 요청에서 같은 코드를 사용합니다.
- **SQL로 신청 데이터 처리** · `participants` 테이블에 신청을 저장하고, 검색·수정에 쓰는 값은 SQL 문과 분리해 쿼리 파라미터로 전달합니다.
- **목록과 상세 조회 구분** · 목록에는 출전 정보를 표시하고 상세 화면에서는 해당 신청의 연락처와 신청 정보도 확인할 수 있습니다.

| 코드 | 역할 |
| --- | --- |
| [`match/urls.py`](https://github.com/DIDI-422/MATCH-HUB/blob/main/match/urls.py) | 신청·조회·수정·취소 URL과 뷰 연결 |
| [`match/views.py`](https://github.com/DIDI-422/MATCH-HUB/blob/main/match/views.py) | 확인 코드 생성, 신청 데이터 조회와 변경 |
| [`match/templates/match/`](https://github.com/DIDI-422/MATCH-HUB/tree/main/match/templates/match) | 홈, 신청, 완료, 목록, 상세, 수정 화면 |
