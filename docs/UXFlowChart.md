# UX FlowChart (v1.0)

## 1. 사용자 여정 다이어그램

```mermaid
graph TD
    Start([에이전트 접속]) --> InputChoice{입력 방식?}
    
    InputChoice -- 파일 업로드 --> FileProcess[음성 파일 처리/STT]
    InputChoice -- 링크 입력 --> LinkProcess[https://charimlab.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC%EC%9B%B9%ED%81%AC%EB%A1%A4%EB%A7%81ch05](https://charimlab.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC%EC%9B%B9%ED%81%AC%EB%A1%A4%EB%A7%81ch05)
    
    FileProcess --> AI[AI 에이전트 분석: 정제/분류/요약]
    LinkProcess --> AI
    
    AI --> Review[결과물 검토 및 화자 매핑]
    
    Review --> Edit{수정 필요?}
    Edit -- Yes --> Review
    Edit -- No --> Publish[Confluence 페이지 업로드]
    
    Publish --> Success([완료 페이지 확인])