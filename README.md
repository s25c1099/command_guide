# command_guide
このリポジトリは、GitおよびROS 2に関するコマンドをキーワード検索できるROS 2パッケージを提供するリポジトリです。  
検索したいキーワードをトピックに送信すると、登録されているコマンドとその説明を返します。  
コマンドを自動実行する機能は無く、利用者が内容を確認して手動で実行する方式です。  

## 機能
* キーワードによるコマンド検索
* 登録されたコマンドと説明の表示
* 該当するコマンドが無い場合のメッセージ表示
* CSVファイルによる検索対象の管理

## 検索可能なキーワード
| キーワード | 内容                    |
| --------- | ----------------------- |
| push      | Gitの変更をGitHubに送信  |
| commit    | Gitの変更を記録          |
| clone     | GitHubのリポジトリを複製  |
| build     | ROS 2パッケージをビルド   |
| run       | ROS 2ノードを実行        |
| topic     | ROS 2トピックを確認      |

キーワードの一部を入力して検索することもできます。

## ノードとトピック
| ノード名             | 機能                                                   |
|---------------------|--------------------------------------------------------|
| command_guide_node  | 受信したキーワードをもとにコマンドを検索し、結果を送信する  |

| トピック名            | 型                       | 役割                       |
|----------------------|--------------------------|----------------------------|
| /command_search      | std_msgs/msg/String       | 検索キーワードを受信する     |
| /command_results     | std_msgs/msg/String       | 検索結果を送信する          |

## 依存関係
本パッケージでは、以下を使用します。

* rclpy
* std_msgs
* ament_index_python

CSVファイルの読み込みにはPython標準ライブラリのcsvおよびpathlibを使用します。  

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
別のターミナルでROS 2の環境とワークスペースを読み込みます。
```
$ source /opt/ros/jazzy/setup.bash
$ source ~/ros2_ws/install/setup.bash
```
検索結果を表示します。
```
$ ros2 topic echo /command_results
```

### 3. キーワードの送信
さらに別のターミナルから検索キーワードを送信します。
```
$ ros2 topic pub --once /command_search std_msgs/msg/String "{data: 'push'}"
```
pushに一致するコマンドと説明が/command_resultsに送信されます。
登録されていないキーワードを送信した場合は、一致するコマンドが無いことを示すメッセージが返されます。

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
