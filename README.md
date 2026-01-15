项目基于PettingZoo的环境创建与测试环境教程，用于检测是否安装成功可以正常使用

PettingZoo项目文档：https://pettingzoo.farama.cn/

用法：
1. 下载文件，跳转到目录pettingzoo_rps_demo
 ```
  cd pettingzoo_rps_demo
```
3. 运行环境创建测试
```
python-m scripts.run_aec
```
5. 运行并行环境创建测试
```
python-m scripts.run_parallel
```
5. 运行测试环境脚本
```
python-m scripts.test_all
```
6. 运行渲染测试
可以使用官方给的
```
python-m scripts.test_render
```
或者
```
python-m scripts.test_render_selfwrite
```
第二个能够看到完整渲染窗口
