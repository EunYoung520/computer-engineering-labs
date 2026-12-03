# Study Archive

대학교 수업에서 작성한 실습 코드와 과제를 정리한 개인 학습 저장소입니다.

## 대표 실습

- [ABot 기울기 제어](./ino/abot_tilt_control/abot_tilt_control.ino) — 직렬 입력으로 받은 두 바이트(pitch·roll)를 좌우 서보의 펄스 폭으로 변환하는 Arduino 실습입니다. 9600 baud와 수신 확인 문자 `1`을 사용합니다. 장비 배선, 입력 값의 해석 범위, 부분 수신 및 연결 끊김 시 동작은 별도 검증이 필요합니다.
- [ABot 서보·LED 시퀀스](./ino/abot_dance/abot_dance.ino) — 두 서보의 펄스 폭과 LED 점멸을 시간 순서대로 제어합니다.

## 📁 Directory

| 폴더 | 내용 |
| --- | --- |
| [`c/`](./c) | C 언어 실습 및 과제 |
| [`cpp/`](./cpp) | C++ 문법, 객체지향 프로그래밍 및 미니 프로젝트 |
| [`java/`](./java) | Java 기초 및 Swing GUI 실습 |
| [`Py/`](./Py) | Python 실습, 데이터 분석 및 Colab 노트북 |
| [`ino/`](./ino) | Arduino 스케치 및 실습 |

### C++ 주제별 실습

- [객체지향·상속과 연산자](./cpp/oop)
- [템플릿](./cpp/templates), [표준 라이브러리](./cpp/stl), [이미지 처리](./cpp/image-processing)
- [초안](./cpp/drafts) — 정리 중인 예제를 보존합니다.

## 🐍 Python · Colab

- [빅데이터분석 활용 기초](./Py/%EB%B9%85%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%B6%84%EC%84%9D%20%ED%99%9C%EC%9A%A9%20%EA%B8%B0%EC%B4%88) — 주차별 실습과 소감이 포함된 연습문제
- [빅데이터분석 입문](./Py/%EB%B9%85%EB%8D%B0%EC%9D%B4%ED%84%B0%EB%B6%84%EC%84%9D%20%EC%9E%85%EB%AC%B8) — Matplotlib, 카드 소비·도서 대출 과제, 데이터 처리 실습

## 🛠️ Mini Projects

- [Breaking Bricks Game](./cpp/projects/breaking-bricks): C++ 벽돌 깨기 게임
- [Spring Pastel Tetris](./cpp/projects/spring-pastel-tetris): 테트리스 프로젝트

## ℹ️ Notes

- 수업 내용 복습과 구현 과정 기록을 목적으로 합니다.
- 코드의 완성도와 실행 환경은 파일마다 다를 수 있습니다.
- 학습 진행에 따라 내용과 폴더 구성을 정리할 예정입니다.
