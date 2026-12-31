// swift-tools-version:5.6
import PackageDescription

let package = Package(
    name: "QaFixture",
    dependencies: [
        .package(url: "https://github.com/apple/swift-nio-http2.git", exact: "1.19.0"),
        .package(url: "https://github.com/Alamofire/Alamofire", exact: "5.6.0"),
    ],
    targets: [
        .target(
            name: "QaFixture",
            dependencies: [
                .product(name: "NIOHTTP2", package: "swift-nio-http2"),
                .product(name: "Alamofire", package: "Alamofire"),
            ]
        ),
    ]
)
