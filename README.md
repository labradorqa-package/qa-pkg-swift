# qa-pkg-swift

SwiftPM 과 CocoaPods 의 파일 형식별로 분석 결과가 맞는지 확인하는 시드입니다. 일부러 취약한 버전을 넣었으니 실제 서비스에 쓰지 마세요.

SwiftPM 폴더는 swift-nio-http2, CocoaPods 폴더는 AFNetworking 버전으로 구분합니다.

| 폴더 | 확인하는 것 | 구분 버전 |
| --- | --- | --- |
| spm-lock-v1 | Package.resolved 버전 1 | http2 1.16.0 |
| spm-lock-v2 | Package.resolved 버전 2 | http2 1.17.0 |
| spm-lock-v3 | Package.resolved 버전 3 | http2 1.18.0 |
| spm-nolock | Package.resolved 없이 Package.swift 에 `exact` 로 고정 | http2 1.19.0 |
| pod-lock | Podfile 과 Podfile.lock | AFNetworking 2.5.1 |
| pod-subspec | 하위 스펙 SDWebImage/WebP 를 씀 | AFNetworking 2.5.2 |
| pod-nolock | Podfile.lock 없이 버전 고정 | AFNetworking 2.5.3 |

Package.resolved 에는 직접 · 하위 구분이 없어 모두 직접으로 적었습니다. AFNetworking/Security 같은 하위 스펙은 나와도 되고 안 나와도 됩니다. nolock 폴더는 파일에 적힌 패키지만 정답입니다.

2026-12-31 기준 스캐너는 한 저장소에 SwiftPM 프로젝트가 여러 개 있으면 하나만 분석합니다. Xcode 프로젝트 모양은 단독으로 확인하려고 `qa-pkg-spm` 저장소로 나눴습니다.

전체 정답은 `expected.json` 에 있습니다.

    python3 tools/check.py <스캔 결과 zip 또는 libraryOutput.json> [--no-dev]
