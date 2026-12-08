import json
import sys
from pathlib import Path
from datetime import datetime, timezone, timedelta


# ① schedule.jsonを読み込む関数
def load_schedule():
    file_path = Path(__file__).parent / "schedule.json"

    if not file_path.exists():
        raise FileNotFoundError("schedule.json が見つかりません。")

    with open(file_path, "r", encoding="utf-8") as f:
        return json.load(f)


# ② 指定した日付の予定を抽出する関数
def filter_by_date(schedule, target_date):
    result = []

    for item in schedule:
        if item["start"][:10] == target_date:
            result.append(item)

    # 開始時刻の早い順に並べる
    result.sort(key=lambda x: x["start"])

    return result


# ③ 予定1件を文字列にする関数
def format_schedule(item):
    start = datetime.fromisoformat(item["start"])
    end = datetime.fromisoformat(item["end"])

    start_time = start.strftime("%H:%M")
    end_time = end.strftime("%H:%M")

    title = item["title"]
    location = item.get("location")

    if location:
        return f"{start_time}-{end_time}  {title}  @{location}"
    else:
        return f"{start_time}-{end_time}  {title}  @（場所なし）"


# メイン処理
def main():

    # コマンドライン引数から日付を取得
    if len(sys.argv) >= 2:
        target_date = sys.argv[1]
    else:
        jst = timezone(timedelta(hours=9))
        target_date = datetime.now(jst).strftime("%Y-%m-%d")

    try:
        # 予定を読み込む
        schedule = load_schedule()

        # 指定日の予定を抽出する
        today_schedule = filter_by_date(schedule, target_date)

        # 件数を表示する
        print(f"{target_date} の予定 {len(today_schedule)} 件")

        # 予定を1件ずつ表示する
        for item in today_schedule:
            print(format_schedule(item))

    except FileNotFoundError as e:
        print(f"エラー: {e}")

    except json.JSONDecodeError:
        print("エラー: schedule.json のJSON形式が正しくありません。")


if __name__ == "__main__":
    main()

