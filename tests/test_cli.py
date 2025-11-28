from scripts.script import main

def create_csv(tmp_path, filename, lines):
    path = tmp_path / filename
    path.write_text("\n".join(lines), encoding="utf-8")
    return path

def test_cli_output(tmp_path, capsys):
    header = "name,position,completed_tasks,performance"
    csv_file = create_csv(tmp_path, "data.csv", [header, "Alex,Backend Developer,10,4"])

    main_args = ["--files", str(csv_file), "--report", "performance"]
    main_args_backup = __import__("sys").argv
    __import__("sys").argv = ["script.py"] + main_args
    try:
        main()
    finally:
        __import__("sys").argv = main_args_backup

    captured = capsys.readouterr()
    assert "Backend Developer" in captured.out
    assert "4" in captured.out
