# command_guide
このリポジトリは、GitおよびROS 2に関するコマンドをキーワード検索できるROS 2パッケージを提供するリポジトリです。  
検索したいキーワードをトピックに送信すると、登録されているコマンドとその説明、使用例およびカテゴリを返します。  
関連キーワードによる検索や、入力したキーワードに近い候補の提案にも対応しています。  
コマンドを自動実行する機能は無く、利用者が内容を確認して手動で実行する方式です。  

## 機能
* キーワードによるコマンド検索
* 大文字・小文字を区別しない検索
* 関連キーワードによる検索
* キーワードの部分一致検索
* 一致するコマンドが無い場合の類似キーワード提案
* コマンドと説明、使用例およびカテゴリの表示
* 空のキーワードが入力された場合のメッセージ表示
* CSVファイルによる検索対象の管理

## 検索可能なキーワード
| キーワード | 内容                    | カテゴリ |
| --------- | ----------------------- | ------- |
| push      | Gitの変更をGitHubに送信  | Git     |
| commit    | Gitの変更を記録          | Git     |
| clone     | GitHubのリポジトリを複製  | Git    |
| build     | ROS 2パッケージをビルド   | ROS 2  |
| run       | ROS 2ノードを実行        | ROS 2   |
| topic     | ROS 2トピックを確認      | ROS 2   |

関連キーワードを使用して検索することもできます。  
例えば、`アップロード`と入力すると`push`のコマンドが検索されます。  
また、`buld`のようにキーワードを間違えて入力した場合は、類似するキーワードとして`build`が提案されます。

## ノードとトピック
| ノード名             | 機能                                                   |
|---------------------|--------------------------------------------------------|
| command_guide_node  | 受信したキーワードをもとにコマンドを検索し、結果を送信する  |

| トピック名            | 型                       | 役割                       |
|----------------------|--------------------------|----------------------------|
| /command_search      | std_msgs/msg/String       | 検索キーワードを受信する     |
| /command_results     | std_msgs/msg/String       | 検索結果を送信する          |

## データ管理
検索対象のコマンドは、data/commands.csvで管理しています。  
CSVファイルには、以下の情報を登録しています。

| 項目                | 内容                  |
| ------------------ | ---------------------- |
| keyword            | 検索用の基本キーワード   |
| related_keywords   | 関連キーワード          |
| title              | コマンドの名称          |
| commands           | 表示するコマンド        |
| description        | コマンドの説明          |
| example            | コマンドの使用例        |
| category           | コマンドの分類          |

検索対象を追加・変更する場合は、CSVファイルを編集します。

## 依存関係
本パッケージでは、以下を使用します。

* ROS 2
* rclpy
* std_msgs
* ament_index_python

CSVファイルの読み込みにはPython標準ライブラリのcsvおよびpathlibを使用します。  

類似キーワードの検索には、Python標準ライブラリのdifflibを使用します。  

追加のPythonライブラリをインストールする必要はありません。

## ビルド方法
ROS 2ワークスペースのsrcディレクトリに移動し、リポジトリを取得します。
```
$ cd ~/ros2_ws/src
$ git clone https://github.com/s25c1099/command_guide.git
```
ワークスペースのルートディレクトリに移動し、ROS 2の環境を読み込みます。
```
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
```
依存関係を確認・インストールします。
```
$ rosdep install -i --from-paths src --rosdistro jazzy -y
```
パッケージをビルドします。
```
$ colcon build --packages-select command_guide
```
ビルドしたパッケージをROS 2から実行できるように、ワークスペースの環境を読み込みます。
```
$ source install/setup.bash
```

## 使用方法
### 1. ノードの起動
ターミナルを開き、ROS 2とワークスペースの環境を読み込んでからノードを起動します。
```
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 run command_guide command_guide
```

### 2. 検索結果の受信
別のターミナルでROS 2の環境とワークスペースを読み込み、検索結果を表示します。
```
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic echo /command_results
```

### 3. キーワードの送信
さらに別のターミナルで環境を読み込み、検索キーワードを送信します。  
例えば、pushを検索する場合は以下の流れで実行します。
```
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
$ ros2 topic pub --once /command_search std_msgs/msg/String "{data: 'push'}"
```
`push`に一致するコマンドと説明が`/command_results`に送信されます。
登録されていないキーワードを送信した場合は、一致するコマンドが無いことを示すメッセージが返されます。

### 4. 関連キーワードによる検索
関連キーワードとして`アップロード`を検索します。
```
$ ros2 topic pub --once /command_search std_msgs/msg/String "{data: 'アップロード'}"
```
`アップロード`が関連キーワードとして登録されている`push`の検索結果が返されます。

### 5. 類似キーワードの提案
`build`の類似キーワードとして`buld`を検索します。
```
$ ros2 topic pub --once /command_search std_msgs/msg/String "{data: 'buld'}"
```
一致するコマンドが無いことを表示し、類似するキーワードを提案します。

### 6. 空のキーワード入力
キーワードが空の状態で検索すると、検索キーワードの入力を促すメッセージが返されます。
```
$ ros2 topic pub --once /command_search std_msgs/msg/String "{data: ''}"
```

## テスト方法
ワークスペースのルートディレクトリで、以下を実行します。
```
$ cd ~/ros2_ws
$ source /opt/ros/jazzy/setup.bash
$ colcon build --packages-select command_guide
$ colcon test --packages-select command_guide
```

テスト結果を詳しく確認するには、以下のコマンドを実行します。
```
$ colcon test-result --verbose
```

## 動作環境
- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3.12

## テスト環境
- Ubuntu 24.04 LTS
- ROS 2 Jazzy
- Python 3.12
  
## LICENSE
* このソフトウェアパッケージは、3条項BSDライセンスの下、再頒布および使用が許可されます。  
* © 2026 Madoka Hori
