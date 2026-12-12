# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__20c075007b = False
def fn_packages_client_ui_primitives_src_icons__20c075007b(state, local_t2p_l16828_efdaf39377_0, local_t2p_l16829_2bc1bc677c_1, local_t2p_l16830_fcc5a25782_2, local_t2p_l16831_9174abbbae_3, local_t2p_l16832_b6a47fff66_4, local_t2p_l16833_4972676441_5, local_t2p_l16834_4fbf350f9d_6, local_t2p_l16835_100da3d5e1_7):
    "Generated function: fn_packages_client_ui_primitives_src_icons__20c075007b"
    global _linked_fn_packages_client_ui_primitives_src_icons__20c075007b, unit_978244ecfe9e, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__20c075007b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__20c075007b = True
    with state._heap.frame(state, (local_t2p_l16828_efdaf39377_0, local_t2p_l16829_2bc1bc677c_1, local_t2p_l16830_fcc5a25782_2, local_t2p_l16831_9174abbbae_3, local_t2p_l16832_b6a47fff66_4, local_t2p_l16833_4972676441_5, local_t2p_l16834_4fbf350f9d_6, local_t2p_l16835_100da3d5e1_7,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_9 = local_t2p_l16828_efdaf39377_0.get()
                _roots.operands[-1].append(value_9)
                value_10 = _Cell(value_9)
                _roots.operands[-1].append(value_10)
                value_11 = local_t2p_l16829_2bc1bc677c_1.get()
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16830_fcc5a25782_2.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = local_t2p_l16831_9174abbbae_3.get()
                _roots.operands[-1].append(value_15)
                value_16 = _Cell(value_15)
                _roots.operands[-1].append(value_16)
                value_17 = local_t2p_l16835_100da3d5e1_7.get()
                _roots.operands[-1].append(value_17)
                value_18 = _Cell(value_17)
                _roots.operands[-1].append(value_18)
                value_19 = local_t2p_l16832_b6a47fff66_4.get()
                _roots.operands[-1].append(value_19)
                value_20 = _storage._copy_37f69ecb266d05(value_19, False)
                _roots.operands[-1].append(value_20)
                value_21 = _Cell(value_20)
                _roots.operands[-1].append(value_21)
                value_22 = local_t2p_l16833_4972676441_5.get()
                _roots.operands[-1].append(value_22)
                value_23 = _storage._copy_37f69ecb266d05(value_22, False)
                _roots.operands[-1].append(value_23)
                value_24 = _Cell(value_23)
                _roots.operands[-1].append(value_24)
                value_25 = local_t2p_l16835_100da3d5e1_7.get()
                _roots.operands[-1].append(value_25)
                value_26 = _Cell(value_25)
                _roots.operands[-1].append(value_26)
                value_27 = _Cell(0.0)
                _roots.operands[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_26, value_27)
                _roots.operands[-1].append(value_28)
                value_29 = _Cell(value_28)
                _roots.operands[-1].append(value_29)
                value_30 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__f0dced9b09(state, value_10, value_12, value_14, value_16, value_18, value_21, value_24, value_29)
                _roots.operands[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__9f89fbc1e9 = False
def fn_packages_client_ui_primitives_src_icons__9f89fbc1e9(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9f89fbc1e9"
    global _linked_fn_packages_client_ui_primitives_src_icons__9f89fbc1e9, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__9f89fbc1e9:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__9f89fbc1e9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__6492f60211.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__66d20ce0a7 = False
def fn_packages_client_ui_primitives_src_icons__66d20ce0a7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__66d20ce0a7"
    global _linked_fn_packages_client_ui_primitives_src_icons__66d20ce0a7, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__66d20ce0a7:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__66d20ce0a7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__2442618146.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__5e80070eec = False
def fn_packages_client_ui_primitives_src_icons__5e80070eec(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5e80070eec"
    global _linked_fn_packages_client_ui_primitives_src_icons__5e80070eec, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__5e80070eec:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__5e80070eec = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__863d40e7a5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__08aed7d0ef = False
def fn_packages_client_ui_primitives_src_icons__08aed7d0ef(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__08aed7d0ef"
    global _linked_fn_packages_client_ui_primitives_src_icons__08aed7d0ef, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__08aed7d0ef:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__08aed7d0ef = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__304018d3d9.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__9e4003059f = False
def fn_packages_client_ui_primitives_src_icons__9e4003059f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9e4003059f"
    global _linked_fn_packages_client_ui_primitives_src_icons__9e4003059f, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__9e4003059f:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__9e4003059f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__2b5b5ac72b.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__4e90fd6307 = False
def fn_packages_client_ui_primitives_src_icons__4e90fd6307(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4e90fd6307"
    global _linked_fn_packages_client_ui_primitives_src_icons__4e90fd6307, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__4e90fd6307:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__4e90fd6307 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__b1bfb246ea.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__00435bf646 = False
def fn_packages_client_ui_primitives_src_icons__00435bf646(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__00435bf646"
    global _linked_fn_packages_client_ui_primitives_src_icons__00435bf646, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__00435bf646:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__00435bf646 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__cc37cc76c3.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__8bb7bed4c4 = False
def fn_packages_client_ui_primitives_src_icons__8bb7bed4c4(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8bb7bed4c4"
    global _linked_fn_packages_client_ui_primitives_src_icons__8bb7bed4c4, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__8bb7bed4c4:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__8bb7bed4c4 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__4d8ab6feb6.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a = False
def fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a"
    global _linked_fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__ebe1d1ba9a = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__0e2134373c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__00e0c90261 = False
def fn_packages_client_ui_primitives_src_icons__00e0c90261(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__00e0c90261"
    global _linked_fn_packages_client_ui_primitives_src_icons__00e0c90261, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__00e0c90261:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__00e0c90261 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__b14d6e91c4.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__2f5bf1496f = False
def fn_packages_client_ui_primitives_src_icons__2f5bf1496f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__2f5bf1496f"
    global _linked_fn_packages_client_ui_primitives_src_icons__2f5bf1496f, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__2f5bf1496f:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__2f5bf1496f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__8fcc292f66.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__78762bece7 = False
def fn_packages_client_ui_primitives_src_icons__78762bece7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__78762bece7"
    global _linked_fn_packages_client_ui_primitives_src_icons__78762bece7, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__78762bece7:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__78762bece7 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__a2860d4513.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__778e93e224 = False
def fn_packages_client_ui_primitives_src_icons__778e93e224(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__778e93e224"
    global _linked_fn_packages_client_ui_primitives_src_icons__778e93e224, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__778e93e224:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__778e93e224 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__6dbac9b36d.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__95597744f3 = False
def fn_packages_client_ui_primitives_src_icons__95597744f3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__95597744f3"
    global _linked_fn_packages_client_ui_primitives_src_icons__95597744f3, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__95597744f3:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__95597744f3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__a4148431fe.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6 = False
def fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6"
    global _linked_fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__ab0bb1f6d6 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__f60ef7dc8c.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__626c164e8f = False
def fn_packages_client_ui_primitives_src_icons__626c164e8f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__626c164e8f"
    global _linked_fn_packages_client_ui_primitives_src_icons__626c164e8f, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__626c164e8f:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__626c164e8f = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__9dacbe50b5.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__0c4f6dcdce = False
def fn_packages_client_ui_primitives_src_icons__0c4f6dcdce(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0c4f6dcdce"
    global _linked_fn_packages_client_ui_primitives_src_icons__0c4f6dcdce, unit_efc8b2d32c4d
    if not _linked_fn_packages_client_ui_primitives_src_icons__0c4f6dcdce:
        from harness._translated.units.packages.client.ui_primitives.src.icons import index_109ac31926 as unit_efc8b2d32c4d
        _linked_fn_packages_client_ui_primitives_src_icons__0c4f6dcdce = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global_packages_client_ui_primitives_src_icons__1c47f9c7ac.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn_packages_client_ui_primitives_src_icons__4870007523 = False
def fn_packages_client_ui_primitives_src_icons__4870007523(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4870007523"
    global _linked_fn_packages_client_ui_primitives_src_icons__4870007523, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__4870007523:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__4870007523 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconSettingsOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__647116319e = False
def fn_packages_client_ui_primitives_src_icons__647116319e(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__647116319e"
    global _linked_fn_packages_client_ui_primitives_src_icons__647116319e, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__647116319e:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__647116319e = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconLikeOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__01761e6807 = False
def fn_packages_client_ui_primitives_src_icons__01761e6807(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__01761e6807"
    global _linked_fn_packages_client_ui_primitives_src_icons__01761e6807, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__01761e6807:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__01761e6807 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDislikeOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__993ebee13a = False
def fn_packages_client_ui_primitives_src_icons__993ebee13a(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__993ebee13a"
    global _linked_fn_packages_client_ui_primitives_src_icons__993ebee13a, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__993ebee13a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__993ebee13a = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconShareOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a73655c2f3 = False
def fn_packages_client_ui_primitives_src_icons__a73655c2f3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a73655c2f3"
    global _linked_fn_packages_client_ui_primitives_src_icons__a73655c2f3, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__a73655c2f3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__a73655c2f3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconAgentPresetOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__4c651a305c = False
def fn_packages_client_ui_primitives_src_icons__4c651a305c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__4c651a305c"
    global _linked_fn_packages_client_ui_primitives_src_icons__4c651a305c, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__4c651a305c:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__4c651a305c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconContextInjectionOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd = False
def fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd"
    global _linked_fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCheckCircleFillRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__9a71693392 = False
def fn_packages_client_ui_primitives_src_icons__9a71693392(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__9a71693392"
    global _linked_fn_packages_client_ui_primitives_src_icons__9a71693392, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__9a71693392:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__9a71693392 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPaperPlaneOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6383c4b051 = False
def fn_packages_client_ui_primitives_src_icons__6383c4b051(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6383c4b051"
    global _linked_fn_packages_client_ui_primitives_src_icons__6383c4b051, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__6383c4b051:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__6383c4b051 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPauseOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__478cfabe09 = False
def fn_packages_client_ui_primitives_src_icons__478cfabe09(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__478cfabe09"
    global _linked_fn_packages_client_ui_primitives_src_icons__478cfabe09, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__478cfabe09:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__478cfabe09 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconFullscreenOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0ea826f0e2 = False
def fn_packages_client_ui_primitives_src_icons__0ea826f0e2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0ea826f0e2"
    global _linked_fn_packages_client_ui_primitives_src_icons__0ea826f0e2, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__0ea826f0e2:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__0ea826f0e2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconProjectAddOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c09624cbd4 = False
def fn_packages_client_ui_primitives_src_icons__c09624cbd4(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c09624cbd4"
    global _linked_fn_packages_client_ui_primitives_src_icons__c09624cbd4, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__c09624cbd4:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__c09624cbd4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconFolderCloseMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__da14f98674 = False
def fn_packages_client_ui_primitives_src_icons__da14f98674(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__da14f98674"
    global _linked_fn_packages_client_ui_primitives_src_icons__da14f98674, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__da14f98674:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__da14f98674 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconListPenOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5dc5be62b3 = False
def fn_packages_client_ui_primitives_src_icons__5dc5be62b3(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5dc5be62b3"
    global _linked_fn_packages_client_ui_primitives_src_icons__5dc5be62b3, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5dc5be62b3:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5dc5be62b3 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPluginPinwheelOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5279b58aaf = False
def fn_packages_client_ui_primitives_src_icons__5279b58aaf(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5279b58aaf"
    global _linked_fn_packages_client_ui_primitives_src_icons__5279b58aaf, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__5279b58aaf:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__5279b58aaf = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPluginPinwheelOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1bffb8371b = False
def fn_packages_client_ui_primitives_src_icons__1bffb8371b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1bffb8371b"
    global _linked_fn_packages_client_ui_primitives_src_icons__1bffb8371b, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__1bffb8371b:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__1bffb8371b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconArchiveOutlineRegular")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__6905ffd8cc = False
def fn_packages_client_ui_primitives_src_icons__6905ffd8cc(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__6905ffd8cc"
    global _linked_fn_packages_client_ui_primitives_src_icons__6905ffd8cc, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__6905ffd8cc:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__6905ffd8cc = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconCompareSplitOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__0b72372450 = False
def fn_packages_client_ui_primitives_src_icons__0b72372450(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__0b72372450"
    global _linked_fn_packages_client_ui_primitives_src_icons__0b72372450, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__0b72372450:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__0b72372450 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconPinOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__8281043184 = False
def fn_packages_client_ui_primitives_src_icons__8281043184(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8281043184"
    global _linked_fn_packages_client_ui_primitives_src_icons__8281043184, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__8281043184:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__8281043184 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("IconDragHandleOutlineMedium")
                _roots.operands[-1].append(value_1)
                value_2 = _Cell(False)
                _roots.operands[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5009____479f551ff5(state, value_1, value_2)
                _roots.operands[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5ddab6360b = False
def fn_packages_client_ui_primitives_src_icons__5ddab6360b(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5ddab6360b"
    global _linked_fn_packages_client_ui_primitives_src_icons__5ddab6360b, unit_d720db95867d
    if not _linked_fn_packages_client_ui_primitives_src_icons__5ddab6360b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_8 as unit_d720db95867d
        _linked_fn_packages_client_ui_primitives_src_icons__5ddab6360b = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_d720db95867d.fn_packages_client_ui_primitives_src_icons__2ee2e39bd2(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_icons__7dab06588f(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__7dab06588f"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_icons__993ebee13a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f0b6b66a89 = False
def fn_packages_client_ui_primitives_src_icons__f0b6b66a89(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f0b6b66a89"
    global _linked_fn_packages_client_ui_primitives_src_icons__f0b6b66a89, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__f0b6b66a89:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__f0b6b66a89 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__6024c40760(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_icons__e8554f2a2d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e8554f2a2d"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_icons__0ac2b6bfdd(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__979cde5cc7 = False
def fn_packages_client_ui_primitives_src_icons__979cde5cc7(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__979cde5cc7"
    global _linked_fn_packages_client_ui_primitives_src_icons__979cde5cc7, unit_c671534e8c34
    if not _linked_fn_packages_client_ui_primitives_src_icons__979cde5cc7:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_2 as unit_c671534e8c34
        _linked_fn_packages_client_ui_primitives_src_icons__979cde5cc7 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c671534e8c34.fn_packages_client_ui_primitives_src_icons__4442a1a95c(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a8673adc8c = False
def fn_packages_client_ui_primitives_src_icons__a8673adc8c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a8673adc8c"
    global _linked_fn_packages_client_ui_primitives_src_icons__a8673adc8c, unit_4b2ea7e94c91
    if not _linked_fn_packages_client_ui_primitives_src_icons__a8673adc8c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_c as unit_4b2ea7e94c91
        _linked_fn_packages_client_ui_primitives_src_icons__a8673adc8c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__514fdec513(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__de000a289c = False
def fn_packages_client_ui_primitives_src_icons__de000a289c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__de000a289c"
    global _linked_fn_packages_client_ui_primitives_src_icons__de000a289c, unit_4b2ea7e94c91
    if not _linked_fn_packages_client_ui_primitives_src_icons__de000a289c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_c as unit_4b2ea7e94c91
        _linked_fn_packages_client_ui_primitives_src_icons__de000a289c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_4b2ea7e94c91.fn_packages_client_ui_primitives_src_icons__a8eb02d0f2(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__376625a84c = False
def fn_packages_client_ui_primitives_src_icons__376625a84c(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__376625a84c"
    global _linked_fn_packages_client_ui_primitives_src_icons__376625a84c, unit_3cdd0762b0a2
    if not _linked_fn_packages_client_ui_primitives_src_icons__376625a84c:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_7 as unit_3cdd0762b0a2
        _linked_fn_packages_client_ui_primitives_src_icons__376625a84c = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_3cdd0762b0a2.fn_packages_client_ui_primitives_src_icons__b771549507(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__3eb61066f4 = False
def fn_packages_client_ui_primitives_src_icons__3eb61066f4(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__3eb61066f4"
    global _linked_fn_packages_client_ui_primitives_src_icons__3eb61066f4, unit_c29b699827ba
    if not _linked_fn_packages_client_ui_primitives_src_icons__3eb61066f4:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_a as unit_c29b699827ba
        _linked_fn_packages_client_ui_primitives_src_icons__3eb61066f4 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c29b699827ba.fn_packages_client_ui_primitives_src_icons__8386f9777f(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1623be04d2 = False
def fn_packages_client_ui_primitives_src_icons__1623be04d2(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1623be04d2"
    global _linked_fn_packages_client_ui_primitives_src_icons__1623be04d2, unit_4d0b791b4783
    if not _linked_fn_packages_client_ui_primitives_src_icons__1623be04d2:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_f as unit_4d0b791b4783
        _linked_fn_packages_client_ui_primitives_src_icons__1623be04d2 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_4d0b791b4783.fn_packages_client_ui_primitives_src_icons__4ff7a2a790(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

def fn_packages_client_ui_primitives_src_icons__8feced5eee(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__8feced5eee"
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = fn_packages_client_ui_primitives_src_icons__1bffb8371b(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f378199154 = False
def fn_packages_client_ui_primitives_src_icons__f378199154(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f378199154"
    global _linked_fn_packages_client_ui_primitives_src_icons__f378199154, unit_c18252fdf5c8
    if not _linked_fn_packages_client_ui_primitives_src_icons__f378199154:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_9 as unit_c18252fdf5c8
        _linked_fn_packages_client_ui_primitives_src_icons__f378199154 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_c18252fdf5c8.fn_packages_client_ui_primitives_src_icons__1dbeaff251(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__fd20a4cf9d = False
def fn_packages_client_ui_primitives_src_icons__fd20a4cf9d(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__fd20a4cf9d"
    global _linked_fn_packages_client_ui_primitives_src_icons__fd20a4cf9d, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__fd20a4cf9d:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__fd20a4cf9d = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__38348b172a(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__31fc83b509 = False
def fn_packages_client_ui_primitives_src_icons__31fc83b509(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__31fc83b509"
    global _linked_fn_packages_client_ui_primitives_src_icons__31fc83b509, unit_33c21925dadd
    if not _linked_fn_packages_client_ui_primitives_src_icons__31fc83b509:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_d as unit_33c21925dadd
        _linked_fn_packages_client_ui_primitives_src_icons__31fc83b509 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_33c21925dadd.fn_packages_client_ui_primitives_src_icons__2cf77d2eaf(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__bb760782f8 = False
def fn_packages_client_ui_primitives_src_icons__bb760782f8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__bb760782f8"
    global _linked_fn_packages_client_ui_primitives_src_icons__bb760782f8, unit_e0efbffcbf9d
    if not _linked_fn_packages_client_ui_primitives_src_icons__bb760782f8:
        from harness._translated.units.packages.client.ui_primitives.src.icons.index_109ac31926.functions import part_6 as unit_e0efbffcbf9d
        _linked_fn_packages_client_ui_primitives_src_icons__bb760782f8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = unit_e0efbffcbf9d.fn_packages_client_ui_primitives_src_icons__47981cd2ff(state)
                _roots.operands[-1].append(value_1)
                _roots.operands[0].append(value_1)
                return value_1
            return None
        except _Return as returned:
            return returned.value
