# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__e48929fb39 = False
def fn_packages_client_ui_primitives_src_icons__e48929fb39(state, local_t2p_l15856_f05ef35424_0, local_t2p_l15857_6f2c94d473_1, local_t2p_l15858_395c680c60_2, local_t2p_l15859_60c2fdbb99_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__e48929fb39"
    global _linked_fn_packages_client_ui_primitives_src_icons__e48929fb39, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__e48929fb39:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__e48929fb39 = True
    with state._heap.frame(state, (local_t2p_l15856_f05ef35424_0, local_t2p_l15857_6f2c94d473_1, local_t2p_l15858_395c680c60_2, local_t2p_l15859_60c2fdbb99_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15859_60c2fdbb99_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12 10L8.70711 6.70711C8.31658 6.31658 7.68342 6.31658 7.29289 6.70711L4 10\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__1af8523c04 = False
def fn_packages_client_ui_primitives_src_icons__1af8523c04(state, local_t2p_l16160_f432a29f32_0, local_t2p_l16161_c967b988f3_1, local_t2p_l16162_2e17cdcf5e_2, local_t2p_l16163_3261505f3f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__1af8523c04"
    global _linked_fn_packages_client_ui_primitives_src_icons__1af8523c04, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__1af8523c04:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__1af8523c04 = True
    with state._heap.frame(state, (local_t2p_l16160_f432a29f32_0, local_t2p_l16161_c967b988f3_1, local_t2p_l16162_2e17cdcf5e_2, local_t2p_l16163_3261505f3f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16163_3261505f3f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M5.54492 2.06738C5.91034 2.06754 6.26318 2.20149 6.53711 2.44336L7.94043 3.68164V4.7998C7.71462 4.74105 7.50367 4.63139 7.32617 4.47461L5.87598 3.19238C5.78477 3.11185 5.66658 3.06754 5.54492 3.06738H2.94922C2.67322 3.06738 2.44946 3.29145 2.44922 3.56738V12.4326C2.44927 12.7087 2.67311 12.9326 2.94922 12.9326H12.9326C13.2086 12.9325 13.4326 12.7086 13.4326 12.4326V8.53613H14.4326V12.4326C14.4326 13.2609 13.7609 13.9325 12.9326 13.9326H2.94922C2.12083 13.9326 1.44927 13.261 1.44922 12.4326V3.56738C1.44946 2.73916 2.12094 2.06738 2.94922 2.06738H5.54492Z\" fill=\"currentColor\"></path><path d=\"M9.75977 4.50208H14.5509\" stroke=\"currentColor\"></path><path d=\"M12.1492 6.89758L12.1492 2.10642\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a8e46b2c8d = False
def fn_packages_client_ui_primitives_src_icons__a8e46b2c8d(state, local_t2p_l16212_57b1db90f9_0, local_t2p_l16213_0c0d351886_1, local_t2p_l16214_47010dd9c5_2, local_t2p_l16215_961a4484bb_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a8e46b2c8d"
    global _linked_fn_packages_client_ui_primitives_src_icons__a8e46b2c8d, unit_4b920c75d4e8, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__a8e46b2c8d:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__a8e46b2c8d = True
    with state._heap.frame(state, (local_t2p_l16212_57b1db90f9_0, local_t2p_l16213_0c0d351886_1, local_t2p_l16214_47010dd9c5_2, local_t2p_l16215_961a4484bb_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16215_961a4484bb_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16212_57b1db90f9_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16213_0c0d351886_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16215_961a4484bb_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__02a1c56042(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__a84e7920c3 = False
def fn_packages_client_ui_primitives_src_icons__a84e7920c3(state, local_t2p_l16232_f588d41b05_0, local_t2p_l16233_27b435c7d4_1, local_t2p_l16234_743abfee3a_2, local_t2p_l16235_90a555f063_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__a84e7920c3"
    global _linked_fn_packages_client_ui_primitives_src_icons__a84e7920c3, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__a84e7920c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__a84e7920c3 = True
    with state._heap.frame(state, (local_t2p_l16232_f588d41b05_0, local_t2p_l16233_27b435c7d4_1, local_t2p_l16234_743abfee3a_2, local_t2p_l16235_90a555f063_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16235_90a555f063_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M13.1967 5.1869C13.7232 4.77378 14.0003 4.30517 14.0001 3.82819C14.0003 3.3512 13.7232 2.88259 13.1967 2.46947C12.6702 2.05635 11.9128 1.71328 11.0006 1.47475C10.0885 1.23621 9.05371 1.11062 8.00039 1.1106C6.94707 1.11057 5.9123 1.23612 5.00009 1.47461C4.08742 1.71301 3.32948 2.05604 2.80249 2.46919C2.2755 2.88235 1.99805 3.35106 1.99805 3.82819C1.99805 4.30531 2.2755 4.77402 2.80249 5.18718C3.32948 5.60033 4.08742 5.94336 5.00009 6.18176C5.9123 6.42025 6.94707 6.5458 8.00039 6.54578C9.05371 6.54575 10.0885 6.42016 11.0006 6.18163C11.9128 5.94309 12.6702 5.60002 13.1967 5.1869Z\" stroke=\"currentColor\"></path><path d=\"M2 3.80371V11.7848\" stroke=\"currentColor\"></path><path d=\"M14 3.80371V11.7848\" stroke=\"currentColor\"></path><path d=\"M2 7.81396C2 8.60524 2.63214 9.36411 3.75736 9.92363C4.88258 10.4832 6.4087 10.7975 8 10.7975C9.5913 10.7975 11.1174 10.4832 12.2426 9.92363C13.3679 9.36411 14 8.60524 14 7.81396\" stroke=\"currentColor\"></path><path d=\"M2 11.7847C2 12.6081 2.63214 13.3977 3.75736 13.98C4.88258 14.5622 6.4087 14.8893 8 14.8893C9.5913 14.8893 11.1174 14.5622 12.2426 13.98C13.3679 13.3977 14 12.6081 14 11.7847\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__66d36009c8 = False
def fn_packages_client_ui_primitives_src_icons__66d36009c8(state):
    "Generated function: fn_packages_client_ui_primitives_src_icons__66d36009c8"
    global _linked_fn_packages_client_ui_primitives_src_icons__66d36009c8, unit_fa6768f26563
    if not _linked_fn_packages_client_ui_primitives_src_icons__66d36009c8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_packages_client_ui_primitives_src_icons__66d36009c8 = True
    with state._heap.frame(state, ()) as _roots:
        try:
            with _roots.heap.statement_context:
                value_1 = _Cell("ICON_ARTWORK")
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
