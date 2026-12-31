// swift-tools-version:5.6
import PackageDescription

let package = Package(
    name: "QaFixture",
    dependencies: [
        .package(url: "https://github.com/apple/swift-nio-http2.git", from: "1.16.0"),
        .package(url: "https://github.com/Alamofire/Alamofire", from: "5.6.0"),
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
