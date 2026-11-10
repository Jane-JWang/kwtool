# kwtool

A semi-automatic tool for web verification.

## Supported Websites

| 网站 | 链接 | 关键词 |
| --- | --- | --- |
| 国家企业信用信息公示系统（企信网） | [www.gsxt.gov.cn](https://www.gsxt.gov.cn/) |  |
| 信用中国 | [www.creditchina.gov.cn](https://www.creditchina.gov.cn/) |  |
| 中国证监会 | [www.csrc.gov.cn](https://www.csrc.gov.cn/) |  |
| 国家金融监督管理总局 | [www.nfra.gov.cn/cn/view/pages/index/jiansuo.html](https://www.nfra.gov.cn/cn/view/pages/index/jiansuo.html) |  |
| 证监会失信查询 | [neris.csrc.gov.cn/shixinchaxun](https://neris.csrc.gov.cn/shixinchaxun/) |  |
| 财政部 | [search.mof.gov.cn/was5/web/search](https://search.mof.gov.cn/was5/web/search) |  |
| 上海证券交易所 | [www.sse.com.cn/home/search/index.shtml](https://www.sse.com.cn/home/search/index.shtml) |  |
| 上交所债券信息网 | [bond.sse.com.cn/home/](https://bond.sse.com.cn/home/) | 每行一个债券简称或六位代码，打印对应的债券信息页 |
| 中国证券投资基金业协会【名录】 | [公募基金管理人名录](https://www.amac.org.cn/fwdt/wyc/jgcprycx/jgcx/gmjjglrml/) | 机构名称 |
| 中国证券投资基金业协会【检索】 | [全站搜索](https://www.amac.org.cn/index/qzss/) |  |
| 深圳证券交易所 | [全站检索](https://www.szse.cn/application/search/index.html) |  |
| 北京证券交易所 | [全站搜索](https://www.bse.cn/select/index/searchInfo.do) |  |
| 市场监管行政处罚文书网 | [cfws.samr.gov.cn/list.html](https://cfws.samr.gov.cn/list.html) |  |
| 百度 | [www.baidu.com](https://www.baidu.com/) |  |
| 中国执行信息公开网（失信被执行人） | [zxgk.court.gov.cn/gkw/html/shixin/index.html](https://zxgk.court.gov.cn/gkw/html/shixin/index.html) | 身份证（可选） |
| 中国执行信息公开网（被执行人信息） | [zxgk.court.gov.cn/gkw/html/zhixing/index.html](https://zxgk.court.gov.cn/gkw/html/zhixing/index.html) | 身份证（可选） |
| 中国裁判文书网 | [wenshu.court.gov.cn](https://wenshu.court.gov.cn/) | 身份证（可选） |
| 人民法院案例库 | [rmfyalk.court.gov.cn/home.html](https://rmfyalk.court.gov.cn/home.html) |  |
| 生态环境部 | [www.mee.gov.cn](https://www.mee.gov.cn/) |  |
| 应急管理部 | [www.mem.gov.cn](https://www.mem.gov.cn/) |  |
| 国家市场监督管理总局 | [www.samr.gov.cn](https://www.samr.gov.cn/) |  |
| 国家发展改革委 | [www.ndrc.gov.cn](https://www.ndrc.gov.cn/) |  |
| 国家税务总局 | [www.chinatax.gov.cn](https://www.chinatax.gov.cn/) |  |
| 注册地国家税务总局全国公布栏（广东、浙江、北京、上海、深圳） | [重大税收违法失信案件信息公布栏](https://www.chinatax.gov.cn/chinatax/c101249/n2020011502/index.html) | 注册地；按省市入口查询重大税收违法失信主体，验证码需在浏览器中完成 |
| 自然资源部 | [www.mnr.gov.cn](https://www.mnr.gov.cn/) |  |
| 住房和城乡建设部 | [www.mohurd.gov.cn](https://www.mohurd.gov.cn/) |  |
| 国家卫生健康委员会 | [www.nhc.gov.cn](https://www.nhc.gov.cn/) |  |
| 国家外汇管理局 | [www.safe.gov.cn](https://www.safe.gov.cn/) |  |
| 中央纪委国家监委 | [www.ccdi.gov.cn](https://www.ccdi.gov.cn/) |  |
| 12309中国检察网 | [www.12309.gov.cn](https://www.12309.gov.cn/) |  |
| 资产证券化分析网（CNABS） | [www.cn-abs.com](https://www.cn-abs.com/) |  |
| 交易协商会 | [www.nafmii.org.cn/hyfw/hyflmd](https://www.nafmii.org.cn/hyfw/hyflmd/) | 名单由网页专属配置选择 |
| 中国人民银行 | [www.pbc.gov.cn](https://www.pbc.gov.cn/jinrongshichangsi/147160/147358/147406/2806822/index.html) | 名单由网页专属配置选择 |
| 中登网 | [www.zhongdengwang.org.cn/out/#/home](https://www.zhongdengwang.org.cn/out/#/home) | 身份证（可选） |
| 注册地省级人民法院（广东、浙江、北京、上海） | 广东省：[search.gdcourts.gov.cn/search/local/208001](https://search.gdcourts.gov.cn/search/local/208001)<br>浙江省：[zjsfgkw.gov.cn](https://zjsfgkw.gov.cn/)<br>北京市：[bjgy.bjcourt.gov.cn](https://bjgy.bjcourt.gov.cn/)<br>上海市：[www.hshfy.sh.cn/shfy/web/search_zh.jsp](https://www.hshfy.sh.cn/shfy/web/search_zh.jsp) | 注册地 |
| 注册地省级纪委监委（广东、浙江、北京、上海） | 广东省：[www.gdjct.gd.gov.cn](https://www.gdjct.gd.gov.cn/)<br>浙江省：[www.zjsjw.gov.cn](https://www.zjsjw.gov.cn/)<br>北京市：[www.bjsupervision.gov.cn](https://www.bjsupervision.gov.cn/)<br>上海市：[www.shjjjc.gov.cn](https://www.shjjjc.gov.cn/) | 注册地 |
| 注册地省级人民检察院（广东、浙江、北京、上海） | 广东省：[www.gd.jcy.gov.cn](http://www.gd.jcy.gov.cn/)<br>浙江省：[www.zjjcy.gov.cn](https://www.zjjcy.gov.cn/)<br>北京市：[www.bjjc.gov.cn](https://www.bjjc.gov.cn/)<br>上海市：[www.sh.jcy.gov.cn](https://www.sh.jcy.gov.cn/) | 注册地 |
| 注册地省市级市场监督管理局（广东、浙江、北京、上海、深圳） | 广东省：[amr.gd.gov.cn](http://amr.gd.gov.cn/)<br>浙江省：[zjamr.zj.gov.cn](https://zjamr.zj.gov.cn/)<br>北京市：[scjgj.beijing.gov.cn](https://scjgj.beijing.gov.cn/)<br>上海市：[scjgj.sh.gov.cn](https://scjgj.sh.gov.cn/)<br>深圳市：[amr.sz.gov.cn](https://amr.sz.gov.cn/) | 注册地 |
| 注册地省市级人民政府（广东、浙江、北京、上海、深圳） | 广东省：[www.gd.gov.cn](https://www.gd.gov.cn/)<br>浙江省：[www.zj.gov.cn](https://www.zj.gov.cn/)<br>北京市：[www.beijing.gov.cn](https://www.beijing.gov.cn/)<br>上海市：[www.shanghai.gov.cn](https://www.shanghai.gov.cn/)<br>深圳市：[www.sz.gov.cn](https://www.sz.gov.cn/) | 注册地 |
| 注册地省市级发展改革部门（广东、浙江、北京、上海、深圳） | 广东省：[drc.gd.gov.cn](https://drc.gd.gov.cn/)<br>浙江省：[fzggw.zj.gov.cn](https://fzggw.zj.gov.cn/)<br>北京市：[fgw.beijing.gov.cn](https://fgw.beijing.gov.cn/)<br>上海市：[fgw.sh.gov.cn](https://fgw.sh.gov.cn/)<br>深圳市：[fgw.sz.gov.cn](https://fgw.sz.gov.cn/) | 注册地 |
| 注册地省市级自然资源部门（广东、浙江、北京、上海、深圳） | 广东省：[nr.gd.gov.cn](https://nr.gd.gov.cn/)<br>浙江省：[zrzyt.zj.gov.cn](https://zrzyt.zj.gov.cn/)<br>北京市：[ghzrzyw.beijing.gov.cn](https://ghzrzyw.beijing.gov.cn/)<br>上海市：[ghzyj.sh.gov.cn](https://ghzyj.sh.gov.cn/)<br>深圳市：[pnr.sz.gov.cn](https://pnr.sz.gov.cn/) | 注册地 |
| 注册地省市级住房城乡建设部门（广东、浙江、北京、上海、深圳） | 广东省：[zfcxjst.gd.gov.cn](https://zfcxjst.gd.gov.cn/)<br>浙江省：[jst.zj.gov.cn](https://jst.zj.gov.cn/)<br>北京市：[zjw.beijing.gov.cn](https://zjw.beijing.gov.cn/)<br>上海市：[zjw.sh.gov.cn](https://zjw.sh.gov.cn/)<br>深圳市：[zjj.sz.gov.cn](https://zjj.sz.gov.cn/) | 注册地 |
| 注册地省市级生态环境部门（广东、浙江、北京、上海、深圳） | 广东省：[gdee.gd.gov.cn](https://gdee.gd.gov.cn/)<br>浙江省：[sthjt.zj.gov.cn](https://sthjt.zj.gov.cn/)<br>北京市：[sthjj.beijing.gov.cn](https://sthjj.beijing.gov.cn/)<br>上海市：[sthj.sh.gov.cn](https://sthj.sh.gov.cn/)<br>深圳市：[meeb.sz.gov.cn](https://meeb.sz.gov.cn/) | 注册地 |
| 注册地省市级税务局（广东、浙江、上海、深圳） | 广东省：[guangdong.chinatax.gov.cn](https://guangdong.chinatax.gov.cn/)<br>浙江省：[zhejiang.chinatax.gov.cn](https://zhejiang.chinatax.gov.cn/)<br>上海市：[shanghai.chinatax.gov.cn](https://shanghai.chinatax.gov.cn/)<br>深圳市：[shenzhen.chinatax.gov.cn](https://shenzhen.chinatax.gov.cn/) | 注册地 |
| 注册地省市级证监局（广东、浙江、北京、上海、深圳） | 广东省：[www.csrc.gov.cn/guangdong](https://www.csrc.gov.cn/guangdong/)<br>浙江省：[www.csrc.gov.cn/zhejiang](https://www.csrc.gov.cn/zhejiang/)<br>北京市：[www.csrc.gov.cn/beijing](https://www.csrc.gov.cn/beijing/)<br>上海市：[www.csrc.gov.cn/shanghai](https://www.csrc.gov.cn/shanghai/)<br>深圳市：[www.csrc.gov.cn/shenzhen](https://www.csrc.gov.cn/shenzhen/) | 注册地 |
| 注册地省市级金融监管局（广东、浙江、北京、上海、深圳） | 广东省：[广东监管局](https://www.nfra.gov.cn/branch/guangdong/view/pages/index/index.html)<br>浙江省：[浙江监管局](https://www.nfra.gov.cn/branch/zhejiang/view/pages/index/jiansuo.html)<br>北京市：[北京监管局](https://www.nfra.gov.cn/branch/beijing/view/pages/index/jiansuo.html)<br>上海市：[上海监管局](https://www.nfra.gov.cn/branch/shanghai/view/pages/index/jiansuo.html)<br>深圳市：[深圳监管局](https://www.nfra.gov.cn/branch/shenzhen/view/pages/index/jiansuo.html) | 注册地 |
| 注册地省市级人民银行分行（广东、浙江、北京、上海、深圳） | 广东省：[guangzhou.pbc.gov.cn](https://guangzhou.pbc.gov.cn/)<br>浙江省：[hangzhou.pbc.gov.cn](https://hangzhou.pbc.gov.cn/)<br>北京市：[beijing.pbc.gov.cn](https://beijing.pbc.gov.cn/)<br>上海市：[shanghai.pbc.gov.cn](https://shanghai.pbc.gov.cn/)<br>深圳市：[shenzhen.pbc.gov.cn](https://shenzhen.pbc.gov.cn/) | 注册地 |
| 注册地省市级外汇局分局（广东、浙江、北京、上海、深圳） | 广东省：[www.safe.gov.cn/guangdong](https://www.safe.gov.cn/guangdong/index.html)<br>浙江省：[www.safe.gov.cn/zhejiang](https://www.safe.gov.cn/zhejiang/index.html)<br>北京市：[www.safe.gov.cn/beijing](https://www.safe.gov.cn/beijing/index.html)<br>上海市：[www.safe.gov.cn/shanghai](https://www.safe.gov.cn/shanghai/index.html)<br>深圳市：[www.safe.gov.cn/shenzhen](https://www.safe.gov.cn/shenzhen/index.html) | 注册地 |
