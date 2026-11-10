from kwtool.adapters.base import SiteAdapter
from kwtool.adapters.baidu import BaiduAdapter
from kwtool.adapters.csrc import CsrcAdapter
from kwtool.adapters.nfra import NfraAdapter
from kwtool.adapters.nafmii import NafmiiAdapter
from kwtool.adapters.pboc import PbocAdapter
from kwtool.adapters.cfws import CfwsAdapter
from kwtool.adapters.cnabs import CnabsAdapter
from kwtool.adapters.creditchina import CreditChinaAdapter
from kwtool.adapters.gsxt import GsxtAdapter
from kwtool.adapters.neris import NerisAdapter
from kwtool.adapters.mof import MofAdapter
from kwtool.adapters.mee import MeeAdapter
from kwtool.adapters.mem import MemAdapter
from kwtool.adapters.samr import SamrAdapter
from kwtool.adapters.ndrc import NdrcAdapter
from kwtool.adapters.sta import StaAdapter
from kwtool.adapters.sta_major_cases import StaMajorCasesAdapter
from kwtool.adapters.ccdi import CcdiAdapter
from kwtool.adapters.prosecutor_12309 import Prosecutor12309Adapter
from kwtool.adapters.wenshu import WenshuAdapter
from kwtool.adapters.rmfyalk import RmfyalkAdapter
from kwtool.adapters.court_regional import RegionalCourtAdapter
from kwtool.adapters.ccdi_regional import RegionalCcdiAdapter
from kwtool.adapters.prosecutor_regional import RegionalProcuratorateAdapter
from kwtool.adapters.samr_regional import RegionalSamrAdapter
from kwtool.adapters.guangdong_regional import GUANGDONG_ADAPTERS
from kwtool.adapters.beijing_regional import RegionalGovernmentAdapter
import kwtool.adapters.expanded_regional  # noqa: F401 - installs branch profiles
from kwtool.adapters.sse import SseAdapter
from kwtool.adapters.sse_bond import SseBondAdapter
from kwtool.adapters.amac_roster import AmacRosterAdapter
from kwtool.adapters.securities_search import AmacSearchAdapter, SzseAdapter, BseAdapter
from kwtool.adapters.zxgk import ShixinAdapter, ZhixingAdapter
from kwtool.adapters.zhongdeng import ZhongdengAdapter
from kwtool.adapters.ministry_search import MnrAdapter, MohurdAdapter, NhcAdapter, SafeAdapter


def registered_adapters() -> dict[str, SiteAdapter]:
    """Register code-defined site adapters here."""
    adapters: tuple[SiteAdapter, ...] = (
        GsxtAdapter(), CreditChinaAdapter(), CsrcAdapter(), NfraAdapter(), CfwsAdapter(),
        NerisAdapter(), MofAdapter(), SseAdapter(), SseBondAdapter(), AmacRosterAdapter(), AmacSearchAdapter(),
        SzseAdapter(), BseAdapter(), BaiduAdapter(),
        ShixinAdapter(), ZhixingAdapter(), WenshuAdapter(), RmfyalkAdapter(), MeeAdapter(),
        MemAdapter(), SamrAdapter(), NdrcAdapter(), StaAdapter(), StaMajorCasesAdapter(),
        CcdiAdapter(), Prosecutor12309Adapter(), NafmiiAdapter(), PbocAdapter(),
        CnabsAdapter(), ZhongdengAdapter(),
        MnrAdapter(), MohurdAdapter(), NhcAdapter(), SafeAdapter(),
        RegionalCourtAdapter(), RegionalCcdiAdapter(), RegionalProcuratorateAdapter(), RegionalSamrAdapter(),
        RegionalGovernmentAdapter(), *(adapter() for adapter in GUANGDONG_ADAPTERS),
    )
    return {adapter.key: adapter for adapter in adapters}
