def add_config_args(parser) -> None:
    parser.add_arg(
        "path",
        help="Default directory path where downloaded files will be saved. "
        "Use absolute path for best results (e.g., '/home/user/Music' or 'C:\\Music').",
    )
    parser.add_arg(
        "-q",
        "--quiet",
        action=True,
        default=False,
        help="Suppress output messages. Errors will still be shown.",
    )
    parser.add_arg(
        "--no-warnings",
        action=False,
        dest="warnings",
        default=True,
        help="Suppress warnings. Errors will still be shown.",
    )
    parser.add_arg(
        "-C",
        "--config-file",
        metavar="PATH",
        help="Path to a custom JSON config file. Overrides the platform-specific default.",
    )
