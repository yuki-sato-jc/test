"""
ExcelファイルをMarkdown形式に変換するスクリプト
"""

import pandas as pd
from pathlib import Path
import sys


def excel_to_markdown(excel_path, output_path=None):
    """
    Excelファイルをmarkdown形式に変換して保存
    
    Args:
        excel_path (str): 入力するExcelファイルのパス
        output_path (str, optional): 出力するMarkdownファイルのパス
                                    指定がない場合は同じ名前の.mdファイルを作成
    
    Returns:
        bool: 成功時True、失敗時False
    """
    try:
        # ファイルの存在確認
        excel_file = Path(excel_path)
        if not excel_file.exists():
            print(f"エラー: ファイルが見つかりません: {excel_path}")
            return False
        
        print(f"ファイル読み込み中: {excel_path}")
        
        # Excelファイ���を読み込み
        excel_file_obj = pd.ExcelFile(excel_path)
        
        # 出力ファイルパスの決定
        if output_path is None:
            output_path = excel_file.stem + ".md"
        
        # Markdownファイルに書き込み
        with open(output_path, 'w', encoding='utf-8') as md_file:
            # 各シートを処理
            for sheet_name in excel_file_obj.sheet_names:
                print(f"処理中: シート '{sheet_name}'")
                
                # シートを読み込み
                df = pd.read_excel(excel_path, sheet_name=sheet_name)
                
                # シート名をMarkdownのヘッダーとして追加
                md_file.write(f"# {sheet_name}\n\n")
                
                # DataFrameをMarkdownテーブルに変換
                markdown_table = df.to_markdown(index=False)
                md_file.write(markdown_table)
                md_file.write("\n\n")
        
        print(f"✓ 変換完了: {output_path}")
        return True
        
    except Exception as e:
        print(f"エラーが発生しました: {e}")
        return False


def main():
    """メイン処理"""
    
    # コマンドライン引数がある場合はそれを使用
    if len(sys.argv) > 1:
        excel_path = sys.argv[1]
        output_path = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        # 対話的に入力を取得
        excel_path = input("Excelファイルのパスを入力してください: ").strip()
        output_path = input("出力ファイルのパスを入力してください（省略可）: ").strip() or None
    
    excel_to_markdown(excel_path, output_path)


if __name__ == "__main__":
    main()
