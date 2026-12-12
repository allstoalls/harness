# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__7a4e2721ae = False
def fn_packages_client_ui_primitives_src_icons__7a4e2721ae(state, local_t2p_l15752_c2dd4172b9_0, local_t2p_l15753_daeda58f4b_1, local_t2p_l15754_706a707dd5_2, local_t2p_l15755_8131bcc5a0_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7a4e2721ae"
    global _linked_fn_packages_client_ui_primitives_src_icons__7a4e2721ae, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__7a4e2721ae:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__7a4e2721ae = True
    with state._heap.frame(state, (local_t2p_l15752_c2dd4172b9_0, local_t2p_l15753_daeda58f4b_1, local_t2p_l15754_706a707dd5_2, local_t2p_l15755_8131bcc5a0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15755_8131bcc5a0_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.37091 11.2501C1.58745 9.89288 1.32067 8.29835 1.61969 6.76006C1.91872 5.22177 2.76342 3.8433 3.99826 2.87846C5.2331 1.91362 6.77494 1.42737 8.33988 1.50925C9.90482 1.59113 11.3875 2.23562 12.5149 3.32406C13.6425 4.41269 14.3387 5.87206 14.4754 7.4334C14.612 8.99474 14.18 10.5529 13.2587 11.8209C12.3375 13.0888 10.9891 13.9813 9.46194 14.3337C8.18691 14.628 6.85895 14.5294 5.64989 14.0605C5.1712 13.8748 4.76962 13.4932 4.26534 13.3967C3.67413 13.2835 2.95257 13.5598 2.03794 14.3337\" stroke=\"currentColor\"></path><path d=\"M8 5V11\" stroke=\"currentColor\"></path><path d=\"M5 8H11\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__448bfc02f5 = False
def fn_packages_client_ui_primitives_src_icons__448bfc02f5(state, local_t2p_l15772_d09d0c5680_0, local_t2p_l15773_744a5c4037_1, local_t2p_l15774_856a7b5b14_2, local_t2p_l15775_c61c9c31ca_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__448bfc02f5"
    global _linked_fn_packages_client_ui_primitives_src_icons__448bfc02f5, unit_2e1a8f204b19, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__448bfc02f5:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_4 as unit_2e1a8f204b19
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__448bfc02f5 = True
    with state._heap.frame(state, (local_t2p_l15772_d09d0c5680_0, local_t2p_l15773_744a5c4037_1, local_t2p_l15774_856a7b5b14_2, local_t2p_l15775_c61c9c31ca_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15775_c61c9c31ca_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15772_d09d0c5680_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15773_744a5c4037_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15775_c61c9c31ca_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_2e1a8f204b19.fn_packages_client_ui_primitives_src_icons__5bd311afd9(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__9327b4f6b7 = False
def fn_packages_client_ui_primitives_src_icons__9327b4f6b7(state, local_t2p_l15808_d9fa97e38d_0, local_t2p_l15809_0a7ddff66e_1, local_t2p_l15810_bf1a501796_2, local_t2p_l15811_188cbbc85d_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9327b4f6b7"
    global _linked_fn_packages_client_ui_primitives_src_icons__9327b4f6b7, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__9327b4f6b7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__9327b4f6b7 = True
    with state._heap.frame(state, (local_t2p_l15808_d9fa97e38d_0, local_t2p_l15809_0a7ddff66e_1, local_t2p_l15810_bf1a501796_2, local_t2p_l15811_188cbbc85d_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15811_188cbbc85d_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.25 8.5L5.49732 11.7473C5.90519 12.1552 6.57263 12.1344 6.95426 11.7018L13.75 4\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1ba4db258d = False
def fn_packages_client_ui_primitives_src_icons__1ba4db258d(state, local_t2p_l15832_98e53bb36e_0, local_t2p_l15833_d30ecc5761_1, local_t2p_l15834_df33677750_2, local_t2p_l15835_53a7fc4516_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1ba4db258d"
    global _linked_fn_packages_client_ui_primitives_src_icons__1ba4db258d, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__1ba4db258d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__1ba4db258d = True
    with state._heap.frame(state, (local_t2p_l15832_98e53bb36e_0, local_t2p_l15833_d30ecc5761_1, local_t2p_l15834_df33677750_2, local_t2p_l15835_53a7fc4516_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15835_53a7fc4516_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M10 4L6.70711 7.29289C6.31658 7.68342 6.31658 8.31658 6.70711 8.70711L10 12\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__741231041a = False
def fn_packages_client_ui_primitives_src_icons__741231041a(state, local_t2p_l15848_6cdc551237_0, local_t2p_l15849_f31003c771_1, local_t2p_l15850_43bb0b3df6_2, local_t2p_l15851_87b3428a81_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__741231041a"
    global _linked_fn_packages_client_ui_primitives_src_icons__741231041a, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__741231041a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__741231041a = True
    with state._heap.frame(state, (local_t2p_l15848_6cdc551237_0, local_t2p_l15849_f31003c771_1, local_t2p_l15850_43bb0b3df6_2, local_t2p_l15851_87b3428a81_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15851_87b3428a81_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M5.5 4.5C5.5 4.40714 5.52586 4.31612 5.57467 4.23713C5.62349 4.15815 5.69334 4.09431 5.77639 4.05279C5.85945 4.01126 5.95242 3.99368 6.0449 4.00202C6.13738 4.01036 6.22572 4.04429 6.3 4.1L10.967 7.6C11.0291 7.64657 11.0795 7.70697 11.1142 7.77639C11.1489 7.84582 11.167 7.92238 11.167 8C11.167 8.07762 11.1489 8.15418 11.1142 8.22361C11.0795 8.29303 11.0291 8.35343 10.967 8.4L6.3 11.9C6.22572 11.9557 6.13738 11.9896 6.0449 11.998C5.95242 12.0063 5.85945 11.9887 5.77639 11.9472C5.69334 11.9057 5.62349 11.8419 5.57467 11.7629C5.52586 11.6839 5.5 11.5929 5.5 11.5V4.5Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__324e0580b8 = False
def fn_packages_client_ui_primitives_src_icons__324e0580b8(state, local_t2p_l15868_44a2219afe_0, local_t2p_l15869_81b378ac44_1, local_t2p_l15870_f93fa4332f_2, local_t2p_l15871_97a84d672b_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__324e0580b8"
    global _linked_fn_packages_client_ui_primitives_src_icons__324e0580b8, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__324e0580b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__324e0580b8 = True
    with state._heap.frame(state, (local_t2p_l15868_44a2219afe_0, local_t2p_l15869_81b378ac44_1, local_t2p_l15870_f93fa4332f_2, local_t2p_l15871_97a84d672b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15871_97a84d672b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15868_44a2219afe_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15869_81b378ac44_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15871_97a84d672b_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__eff5bf16f8(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__538602b3a3 = False
def fn_packages_client_ui_primitives_src_icons__538602b3a3(state, local_t2p_l15904_6053a35c7b_0, local_t2p_l15905_45463f55a4_1, local_t2p_l15906_3f3f129aee_2, local_t2p_l15907_91dd6efafa_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__538602b3a3"
    global _linked_fn_packages_client_ui_primitives_src_icons__538602b3a3, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__538602b3a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__538602b3a3 = True
    with state._heap.frame(state, (local_t2p_l15904_6053a35c7b_0, local_t2p_l15905_45463f55a4_1, local_t2p_l15906_3f3f129aee_2, local_t2p_l15907_91dd6efafa_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15907_91dd6efafa_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M13.537 8.12098L12.3983 12.8455C12.1818 13.7438 11.378 14.3769 10.454 14.3769L9.35595 14.3769H7.43799H5.16577C3.50892 14.3769 2.16577 13.0337 2.16577 11.3769V7.88668C2.16577 7.33439 2.61349 6.88668 3.16577 6.88668H4.02665C5.84943 6.88668 7.38083 3.28711 7.67689 2.54578C7.71259 2.45639 7.73501 2.36373 7.77922 2.27824C7.86506 2.11221 8.08228 1.87578 8.59039 2.07775C10.3291 2.76886 9.23144 6.04071 8.96955 6.75058C8.94502 6.81707 8.99495 6.88668 9.06581 6.88668H12.5648C13.2119 6.88668 13.6886 7.49192 13.537 8.12098Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5a7b9c9027 = False
def fn_packages_client_ui_primitives_src_icons__5a7b9c9027(state, local_t2p_l15908_f2cb3a9074_0, local_t2p_l15909_d1f14958ed_1, local_t2p_l15910_17784b0139_2, local_t2p_l15911_2eaf95c646_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5a7b9c9027"
    global _linked_fn_packages_client_ui_primitives_src_icons__5a7b9c9027, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__5a7b9c9027:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__5a7b9c9027 = True
    with state._heap.frame(state, (local_t2p_l15908_f2cb3a9074_0, local_t2p_l15909_d1f14958ed_1, local_t2p_l15910_17784b0139_2, local_t2p_l15911_2eaf95c646_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15911_2eaf95c646_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15908_f2cb3a9074_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15909_d1f14958ed_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15911_2eaf95c646_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = fn_packages_client_ui_primitives_src_icons__538602b3a3(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__b19580098f = False
def fn_packages_client_ui_primitives_src_icons__b19580098f(state, local_t2p_l15968_1fe8a0fa15_0, local_t2p_l15969_a22ef9adbf_1, local_t2p_l15970_d5b5665a66_2, local_t2p_l15971_c39e567db8_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__b19580098f"
    global _linked_fn_packages_client_ui_primitives_src_icons__b19580098f, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__b19580098f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__b19580098f = True
    with state._heap.frame(state, (local_t2p_l15968_1fe8a0fa15_0, local_t2p_l15969_a22ef9adbf_1, local_t2p_l15970_d5b5665a66_2, local_t2p_l15971_c39e567db8_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15971_c39e567db8_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.51867 12.3282C7.29816 12.6011 8.16475 12.6514 9.02269 12.4216C9.57879 12.2726 10.0784 12.0185 10.5087 11.6888C10.7819 12.0555 11.1606 12.3304 11.5913 12.4805C10.9688 13.029 10.2149 13.4478 9.35911 13.6771C8.13946 14.0038 6.90632 13.8971 5.82126 13.4533C6.15821 13.1562 6.4021 12.7652 6.51867 12.3282ZM9.17629 2.89409C11.1101 3.34433 12.739 4.81872 13.2889 6.87043C13.4219 7.3665 13.4811 7.8649 13.4774 8.35466C13.0924 8.13213 12.6422 8.01837 12.1741 8.05276L12.1711 8.05257C12.1539 7.77199 12.109 7.48889 12.0334 7.20684C11.6363 5.72533 10.5048 4.6372 9.13549 4.22844C9.25559 3.87667 9.29214 3.49087 9.22309 3.09892C9.2108 3.02922 9.19451 2.96108 9.17629 2.89409ZM4.7311 3.89107L4.78302 4.11879C4.87648 4.4488 5.04146 4.74263 5.25579 4.98896C3.98078 6.01355 3.35848 7.72904 3.8089 9.41059C3.81828 9.44559 3.82866 9.48025 3.83885 9.51479C3.38217 9.61268 2.98548 9.84137 2.68107 10.1556C2.63414 10.022 2.5897 9.88632 2.55244 9.74726C1.93301 7.43489 2.86717 5.07173 4.71504 3.76697L4.7311 3.89107Z\" fill=\"currentColor\"></path><path d=\"M7.99136 5.28105C8.87501 5.28105 9.59136 4.56471 9.59136 3.68105C9.59136 2.7974 8.87501 2.08105 7.99136 2.08105C7.1077 2.08105 6.39136 2.7974 6.39136 3.68105C6.39136 4.56471 7.1077 5.28105 7.99136 5.28105Z\" stroke=\"currentColor\"></path><path d=\"M3.94009 12.9417C4.82374 12.9417 5.54009 12.2254 5.54009 11.3417C5.54009 10.458 4.82374 9.7417 3.94009 9.7417C3.05643 9.7417 2.34009 10.458 2.34009 11.3417C2.34009 12.2254 3.05643 12.9417 3.94009 12.9417Z\" stroke=\"currentColor\"></path><path d=\"M12.0851 12.9417C12.9688 12.9417 13.6851 12.2254 13.6851 11.3417C13.6851 10.458 12.9688 9.7417 12.0851 9.7417C11.2015 9.7417 10.4851 10.458 10.4851 11.3417C10.4851 12.2254 11.2015 12.9417 12.0851 12.9417Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__d7ba121e09 = False
def fn_packages_client_ui_primitives_src_icons__d7ba121e09(state, local_t2p_l15996_5358bcdb32_0, local_t2p_l15997_07ae3995e6_1, local_t2p_l15998_7c69a647b4_2, local_t2p_l15999_6dd10ce585_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__d7ba121e09"
    global _linked_fn_packages_client_ui_primitives_src_icons__d7ba121e09, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__d7ba121e09:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__d7ba121e09 = True
    with state._heap.frame(state, (local_t2p_l15996_5358bcdb32_0, local_t2p_l15997_07ae3995e6_1, local_t2p_l15998_7c69a647b4_2, local_t2p_l15999_6dd10ce585_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15999_6dd10ce585_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15996_5358bcdb32_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15997_07ae3995e6_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15999_6dd10ce585_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__4558e5f1a4(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e5e7dc24fe = False
def fn_packages_client_ui_primitives_src_icons__e5e7dc24fe(state, local_t2p_l16004_fca24a2834_0, local_t2p_l16005_81f54435fd_1, local_t2p_l16006_fde24f921a_2, local_t2p_l16007_da77b24665_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e5e7dc24fe"
    global _linked_fn_packages_client_ui_primitives_src_icons__e5e7dc24fe, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__e5e7dc24fe:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__e5e7dc24fe = True
    with state._heap.frame(state, (local_t2p_l16004_fca24a2834_0, local_t2p_l16005_81f54435fd_1, local_t2p_l16006_fde24f921a_2, local_t2p_l16007_da77b24665_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16007_da77b24665_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16004_fca24a2834_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16005_81f54435fd_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16007_da77b24665_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__3e5e50081c(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__2d36d7b8ec = False
def fn_packages_client_ui_primitives_src_icons__2d36d7b8ec(state, local_t2p_l16040_2139e0a83d_0, local_t2p_l16041_1a2af8fd66_1, local_t2p_l16042_0f3e7b924d_2, local_t2p_l16043_915c38fe71_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2d36d7b8ec"
    global _linked_fn_packages_client_ui_primitives_src_icons__2d36d7b8ec, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__2d36d7b8ec:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__2d36d7b8ec = True
    with state._heap.frame(state, (local_t2p_l16040_2139e0a83d_0, local_t2p_l16041_1a2af8fd66_1, local_t2p_l16042_0f3e7b924d_2, local_t2p_l16043_915c38fe71_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16043_915c38fe71_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-linecap=\"round\" stroke-linejoin=\"round\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.87 2.6a1.33 1.33 0 0 1 2.26 0l5.34 9.33A1.33 1.33 0 0 1 13.33 14H2.67a1.33 1.33 0 0 1-1.14-2.07Z\" stroke=\"currentColor\"></path><path d=\"M8 6v3m0 2.33h.01\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__85d23c1b46 = False
def fn_packages_client_ui_primitives_src_icons__85d23c1b46(state, local_t2p_l16056_50db3e6a74_0, local_t2p_l16057_5441f7290c_1, local_t2p_l16058_3d9528a894_2, local_t2p_l16059_b46ddb5bdf_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__85d23c1b46"
    global _linked_fn_packages_client_ui_primitives_src_icons__85d23c1b46, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__85d23c1b46:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__85d23c1b46 = True
    with state._heap.frame(state, (local_t2p_l16056_50db3e6a74_0, local_t2p_l16057_5441f7290c_1, local_t2p_l16058_3d9528a894_2, local_t2p_l16059_b46ddb5bdf_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16059_b46ddb5bdf_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.18 8.2275C7.5620898 8.2275 8.6825 7.1070898 8.6825 5.725C8.6825 4.3429102 7.5620898 3.2225 6.18 3.2225C4.7979102 3.2225 3.6775 4.3429102 3.6775 5.725C3.6775 7.1070898 4.7979102 8.2275 6.18 8.2275Z\" stroke=\"currentColor\"></path><path d=\"M1.63 13.915C1.63 11.185 3.905 10.0475 6.18 10.0475C8.455 10.0475 10.73 11.185 10.73 13.915\" stroke=\"currentColor\"></path><path d=\"M10.275 3.359C11.3215 3.7685 12.0495 4.6785 12.0495 5.725C12.0495 6.7715 11.3215 7.6815 10.275 8.091\" stroke=\"currentColor\"></path><path d=\"M12.004 10.366C13.369 11.003 14.37 12.186 14.37 13.915\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__e3f31927f3 = False
def fn_packages_client_ui_primitives_src_icons__e3f31927f3(state, local_t2p_l16188_f46550aa96_0, local_t2p_l16189_ce3a213154_1, local_t2p_l16190_c79eaf4c5f_2, local_t2p_l16191_a190493f66_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e3f31927f3"
    global _linked_fn_packages_client_ui_primitives_src_icons__e3f31927f3, unit_7ad2fc376d87, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__e3f31927f3:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_7 as unit_7ad2fc376d87
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__e3f31927f3 = True
    with state._heap.frame(state, (local_t2p_l16188_f46550aa96_0, local_t2p_l16189_ce3a213154_1, local_t2p_l16190_c79eaf4c5f_2, local_t2p_l16191_a190493f66_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16191_a190493f66_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16188_f46550aa96_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16189_ce3a213154_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16191_a190493f66_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_7ad2fc376d87.fn_packages_client_ui_primitives_src_icons__e44f049435(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f049e78be5 = False
def fn_packages_client_ui_primitives_src_icons__f049e78be5(state, local_t2p_l16244_d68509efdc_0, local_t2p_l16245_b51b2f6aa4_1, local_t2p_l16246_e0d7d50f5a_2, local_t2p_l16247_345424a1f5_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f049e78be5"
    global _linked_fn_packages_client_ui_primitives_src_icons__f049e78be5, unit_11a630c1f811, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__f049e78be5:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_a as unit_11a630c1f811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__f049e78be5 = True
    with state._heap.frame(state, (local_t2p_l16244_d68509efdc_0, local_t2p_l16245_b51b2f6aa4_1, local_t2p_l16246_e0d7d50f5a_2, local_t2p_l16247_345424a1f5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16247_345424a1f5_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16244_d68509efdc_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16245_b51b2f6aa4_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16247_345424a1f5_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_11a630c1f811.fn_packages_client_ui_primitives_src_icons__16a9dc7bc8(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6388bc972e = False
def fn_packages_client_ui_primitives_src_icons__6388bc972e(state, local_t2p_l16288_997583358f_0, local_t2p_l16289_0472d64d7d_1, local_t2p_l16290_25520ce16c_2, local_t2p_l16291_741b9dc1b5_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6388bc972e"
    global _linked_fn_packages_client_ui_primitives_src_icons__6388bc972e, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__6388bc972e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__6388bc972e = True
    with state._heap.frame(state, (local_t2p_l16288_997583358f_0, local_t2p_l16289_0472d64d7d_1, local_t2p_l16290_25520ce16c_2, local_t2p_l16291_741b9dc1b5_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16291_741b9dc1b5_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M14.5001 8C14.5 9.28552 14.1188 10.5422 13.4045 11.611C12.6903 12.6799 11.6752 13.5129 10.4875 14.0049C9.29982 14.4968 7.99295 14.6255 6.73212 14.3747C5.4713 14.124 4.31314 13.505 3.4041 12.596C2.49514 11.687 1.87614 10.5288 1.62537 9.26798C1.37459 8.00716 1.50331 6.70028 1.99525 5.51261C2.48719 4.32494 3.32025 3.30981 4.3891 2.59557C5.45795 1.88134 6.71458 1.50008 8.0001 1.5\" stroke=\"currentColor\"></path><path d=\"M11.5 8C11.5001 8.69227 11.2948 9.36901 10.9102 9.94463C10.5257 10.5202 9.97901 10.9689 9.33944 11.2338C8.69986 11.4987 7.99609 11.5681 7.31712 11.433C6.63816 11.2979 6.01449 10.9645 5.52501 10.475C5.03548 9.98552 4.70209 9.36185 4.56702 8.68289C4.43195 8.00392 4.50127 7.30015 4.76619 6.66057C5.03112 6.021 5.47976 5.47436 6.05538 5.08978C6.631 4.70519 7.30774 4.49995 8.00001 4.5\" stroke=\"currentColor\"></path><path d=\"M8.00024 7.99976L11.2 4.80005\" stroke=\"currentColor\"></path><path d=\"M12.4719 5.62245C12.4246 5.66972 12.3569 5.69025 12.2913 5.67715L10.7814 5.37555C10.7022 5.35972 10.6402 5.29781 10.6244 5.2186L10.3228 3.70866C10.3097 3.6431 10.3302 3.57533 10.3775 3.52806L12.1826 1.723C12.2863 1.61929 12.4627 1.65879 12.5122 1.79684L12.9271 2.95225C12.9472 3.00847 12.9915 3.05272 13.0477 3.07291L14.2031 3.48774C14.3412 3.5373 14.3807 3.71368 14.277 3.81739L12.4719 5.62245Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0583ceb79b = False
def fn_packages_client_ui_primitives_src_icons__0583ceb79b(state, local_t2p_l16332_3f104f7cec_0, local_t2p_l16333_b7d139770c_1, local_t2p_l16334_c562425bd7_2, local_t2p_l16335_b1e8ffd20f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0583ceb79b"
    global _linked_fn_packages_client_ui_primitives_src_icons__0583ceb79b, unit_4b920c75d4e8, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__0583ceb79b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__0583ceb79b = True
    with state._heap.frame(state, (local_t2p_l16332_3f104f7cec_0, local_t2p_l16333_b7d139770c_1, local_t2p_l16334_c562425bd7_2, local_t2p_l16335_b1e8ffd20f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16335_b1e8ffd20f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16332_3f104f7cec_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16333_b7d139770c_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16335_b1e8ffd20f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__a8cfa06e55(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3c4436fb6f = False
def fn_packages_client_ui_primitives_src_icons__3c4436fb6f(state, local_t2p_l16514_03da5087be_0, local_t2p_l16515_b802f85695_1, local_t2p_l16516_c1b4221c28_2, local_t2p_l16517_f6101cca00_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3c4436fb6f"
    global _linked_fn_packages_client_ui_primitives_src_icons__3c4436fb6f, unit_978244ecfe9e, unit_a30aa3378b56
    if not _linked_fn_packages_client_ui_primitives_src_icons__3c4436fb6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_d as unit_a30aa3378b56
        _linked_fn_packages_client_ui_primitives_src_icons__3c4436fb6f = True
    with state._heap.frame(state, (local_t2p_l16514_03da5087be_0, local_t2p_l16515_b802f85695_1, local_t2p_l16516_c1b4221c28_2, local_t2p_l16517_f6101cca00_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16517_f6101cca00_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16514_03da5087be_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16515_b802f85695_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16517_f6101cca00_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_a30aa3378b56.fn_packages_client_ui_primitives_src_icons__0ad7fbbaca(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__030bbdc79f = False
def fn_packages_client_ui_primitives_src_icons__030bbdc79f(state, local_t2p_l16522_ce4cfaf099_0, local_t2p_l16523_9be6187cbb_1, local_t2p_l16524_e8165867d2_2, local_t2p_l16525_983b0180f0_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__030bbdc79f"
    global _linked_fn_packages_client_ui_primitives_src_icons__030bbdc79f, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__030bbdc79f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__030bbdc79f = True
    with state._heap.frame(state, (local_t2p_l16522_ce4cfaf099_0, local_t2p_l16523_9be6187cbb_1, local_t2p_l16524_e8165867d2_2, local_t2p_l16525_983b0180f0_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16525_983b0180f0_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16522_ce4cfaf099_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16523_9be6187cbb_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16525_983b0180f0_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__033fbd96b9(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value
