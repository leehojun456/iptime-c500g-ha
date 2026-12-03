# ipTIME C500G · Home Assistant 애드온

ipTIME C500G의 RTSP 영상 스트림을 Home Assistant OS의 Generic Camera로 전달합니다. 영상은 재인코딩 없이 중계합니다. 첫 버전은 카메라 한 대의 실시간 영상 연결에 초점을 맞췄습니다. PTZ, 움직임 이벤트, 양방향 음성 및 녹화는 범위 밖입니다.

## 설치

1. ipTIME CCTV 앱에서 C500G의 RTSP 기능을 켜고 전용 비밀번호를 설정합니다. 공유기에서 카메라의 내부 IP를 확인합니다. Home Assistant에서 카메라의 TCP 554 포트에 닿아야 합니다.
2. Home Assistant의 **설정 → 앱(애드온) → 앱 설치(애드온 스토어)**를 엽니다. 우측 상단 **⋮ → 저장소**에서 이 앱을 호스팅하는 Git 저장소의 HTTPS 주소를 추가합니다.
3. **ipTIME Camera Apps**의 **ipTIME C500G**를 설치합니다.
4. 앱의 **구성**에서 `camera_host`에 카메라의 내부 IP 또는 DNS 이름을 입력하고 `camera_password`에 RTSP 전용 비밀번호를 입력합니다. 저장하고 시작합니다. 비밀번호에 특수 문자가 있어도 원문 그대로 입력합니다.
5. **설정 → 기기 및 서비스 → 통합 구성요소 추가 → Generic Camera**를 엽니다. **Stream Source URL**에 `rtsp://127.0.0.1:18554/c500g`를 입력하고 **RTSP transport**는 `TCP`를 선택합니다. **Still Image URL**은 비워 둡니다.
6. 생성된 카메라 엔티티를 대시보드에 추가합니다. Picture Entity 카드에서 실시간 영상이 필요하면 `camera_view: live`를 설정합니다.

## 연결 확인

- 앱 로그의 RTSP 주소는 설정이 생성됐다는 뜻입니다. 연결 여부는 Generic Camera에서 영상을 열어 확인합니다.
- 영상이 나오지 않으면 카메라 IP, RTSP 활성화 상태와 전용 비밀번호를 확인합니다. 같은 LAN의 VLC에서 제조사 형식인 `rtsp://admin:비밀번호@카메라IP:554/onvif1`로 원본 영상을 확인할 수 있습니다. URL에서 예약 문자는 퍼센트 인코딩합니다.
- 기본 중계 주소는 `127.0.0.1:18554`입니다. 로그에 `address already in use`가 나오면 앱 설정의 `relay_port`를 빈 포트(예: `18555`)로 바꾸고 저장한 뒤 재시작합니다. Generic Camera의 스트림 주소도 같은 포트로 바꿉니다(예: `rtsp://127.0.0.1:18555/c500g`). 카메라 원본의 TCP 554 포트는 그대로 사용합니다. 공유기 포트포워딩은 필요 없습니다. VLC에서 원본 연결을 시험할 때는 카메라 IP를 사용합니다.
- 지원 아키텍처는 amd64와 aarch64입니다. 첫 설치 시 go2rtc 기반 이미지를 받기 위해 인터넷 연결이 필요합니다.

[ipTIME RTSP 설정](https://iptime.com/support/faq/26651) · [Generic Camera](https://www.home-assistant.io/integrations/generic/) · [Home Assistant 앱 구성](https://contributors.home-assistant.io/apps/reference/configuration/) · [go2rtc v1.9.13](https://github.com/AlexxIT/go2rtc/releases/tag/v1.9.13)


