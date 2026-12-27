def add_search_args(parser) -> None:
    parser.add_arg("query", help="Search query string")
    parser.add_arg(
        "-l",
        "--limit",
        type=int,
        choices=range(1, 101),
        default=10,
        metavar="1-100",
        help="Maximum number of results to return (default: 10)",
    )
    parser.add_arg(
        "-v",
        "--yt-video",
        action=True,
        default=False,
        help="Search for YouTube videos instead of music tracks",
    )
    parser.add_arg(
        "-a",
        "--album",
        action=True,
        default=False,
        help="Search for albums instead of individual tracks",
    )
    parser.add_arg(
        "-r",
        "--raw",
        action=True,
        default=False,
        help="Output results in raw format (Python dict representation)",
    )
    parser.add_arg(
        "-u",
        "--only-url",
        action=True,
        default=False,
        help="Output only the URLs without any formatting",
    )
