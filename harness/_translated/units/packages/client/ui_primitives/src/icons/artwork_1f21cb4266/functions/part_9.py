# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_packages_client_ui_primitives_src_icons__ddac84cecd = False
def fn_packages_client_ui_primitives_src_icons__ddac84cecd(state, local_t2p_l15748_8828cfa283_0, local_t2p_l15749_ea51f9a328_1, local_t2p_l15750_fe41ba00ac_2, local_t2p_l15751_6ae7964389_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__ddac84cecd"
    global _linked_fn_packages_client_ui_primitives_src_icons__ddac84cecd, unit_978244ecfe9e, unit_9ab0694149e1
    if not _linked_fn_packages_client_ui_primitives_src_icons__ddac84cecd:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_f as unit_9ab0694149e1
        _linked_fn_packages_client_ui_primitives_src_icons__ddac84cecd = True
    with state._heap.frame(state, (local_t2p_l15748_8828cfa283_0, local_t2p_l15749_ea51f9a328_1, local_t2p_l15750_fe41ba00ac_2, local_t2p_l15751_6ae7964389_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15751_6ae7964389_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15748_8828cfa283_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15749_ea51f9a328_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15751_6ae7964389_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_9ab0694149e1.fn_packages_client_ui_primitives_src_icons__36c4d74b22(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__43873b06ea = False
def fn_packages_client_ui_primitives_src_icons__43873b06ea(state, local_t2p_l15780_1b861d88fd_0, local_t2p_l15781_459df63b06_1, local_t2p_l15782_40555d72d2_2, local_t2p_l15783_a239324f3f_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__43873b06ea"
    global _linked_fn_packages_client_ui_primitives_src_icons__43873b06ea, unit_11a630c1f811, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__43873b06ea:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_a as unit_11a630c1f811
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__43873b06ea = True
    with state._heap.frame(state, (local_t2p_l15780_1b861d88fd_0, local_t2p_l15781_459df63b06_1, local_t2p_l15782_40555d72d2_2, local_t2p_l15783_a239324f3f_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15783_a239324f3f_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15780_1b861d88fd_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15781_459df63b06_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15783_a239324f3f_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_11a630c1f811.fn_packages_client_ui_primitives_src_icons__27365c47df(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c543d71728 = False
def fn_packages_client_ui_primitives_src_icons__c543d71728(state, local_t2p_l15884_4006e43e6c_0, local_t2p_l15885_44af60da66_1, local_t2p_l15886_f38bf8274c_2, local_t2p_l15887_59bf21f9c2_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c543d71728"
    global _linked_fn_packages_client_ui_primitives_src_icons__c543d71728, unit_978244ecfe9e, unit_ab99c442d229
    if not _linked_fn_packages_client_ui_primitives_src_icons__c543d71728:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_8 as unit_ab99c442d229
        _linked_fn_packages_client_ui_primitives_src_icons__c543d71728 = True
    with state._heap.frame(state, (local_t2p_l15884_4006e43e6c_0, local_t2p_l15885_44af60da66_1, local_t2p_l15886_f38bf8274c_2, local_t2p_l15887_59bf21f9c2_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15887_59bf21f9c2_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l15884_4006e43e6c_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l15885_44af60da66_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l15887_59bf21f9c2_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_ab99c442d229.fn_packages_client_ui_primitives_src_icons__2f081a0e21(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__f9044415fa = False
def fn_packages_client_ui_primitives_src_icons__f9044415fa(state, local_t2p_l15920_e40442c0aa_0, local_t2p_l15921_26ee80522c_1, local_t2p_l15922_82bc357119_2, local_t2p_l15923_9d134b9b08_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__f9044415fa"
    global _linked_fn_packages_client_ui_primitives_src_icons__f9044415fa, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__f9044415fa:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__f9044415fa = True
    with state._heap.frame(state, (local_t2p_l15920_e40442c0aa_0, local_t2p_l15921_26ee80522c_1, local_t2p_l15922_82bc357119_2, local_t2p_l15923_9d134b9b08_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15923_9d134b9b08_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M2.46302 8.06749L3.60171 3.34299C3.81822 2.44467 4.62196 1.81162 5.546 1.8116L6.64406 1.81158L8.56202 1.81158L10.8342 1.81158C12.4911 1.81158 13.8342 3.15473 13.8342 4.81158L13.8342 8.3018C13.8342 8.85408 13.3865 9.3018 12.8342 9.3018L11.9734 9.3018C10.1506 9.3018 8.61918 12.9014 8.32311 13.6427C8.28741 13.7321 8.26499 13.8247 8.22078 13.9102C8.13494 14.0763 7.91772 14.3127 7.40961 14.1107C5.67089 13.4196 6.76856 10.1478 7.03045 9.43789C7.05498 9.37141 7.00505 9.3018 6.93419 9.3018L3.43519 9.3018C2.78811 9.3018 2.31141 8.69656 2.46302 8.06749Z\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c7b8376cd3 = False
def fn_packages_client_ui_primitives_src_icons__c7b8376cd3(state, local_t2p_l15944_16755bbcb3_0, local_t2p_l15945_cc4a9d9127_1, local_t2p_l15946_d27ad42700_2, local_t2p_l15947_cdd4c28598_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c7b8376cd3"
    global _linked_fn_packages_client_ui_primitives_src_icons__c7b8376cd3, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__c7b8376cd3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__c7b8376cd3 = True
    with state._heap.frame(state, (local_t2p_l15944_16755bbcb3_0, local_t2p_l15945_cc4a9d9127_1, local_t2p_l15946_d27ad42700_2, local_t2p_l15947_cdd4c28598_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l15947_cdd4c28598_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M6.15479 4.91687H9.84543\" stroke=\"currentColor\"></path><path d=\"M11.8798 9.55347V2.71525C11.8798 2.37416 11.564 2.09766 11.1744 2.09766H4.82577C4.43618 2.09766 4.12036 2.37416 4.12036 2.71525V9.55347\" stroke=\"currentColor\"></path><path d=\"M2.28735 13.8022V8.84792C2.28735 8.77514 2.36262 8.72673 2.42884 8.75693L13.2936 13.7112C13.3914 13.7558 13.3596 13.9022 13.2521 13.9022H2.38735C2.33213 13.9022 2.28735 13.8575 2.28735 13.8022Z\" stroke=\"currentColor\"></path><path d=\"M7.46929 10.979L13.5783 8.7416C13.6435 8.7177 13.7126 8.76601 13.7126 8.83551L13.7125 13.8022C13.7125 13.8574 13.6678 13.9022 13.6125 13.9022H7.99999\" stroke=\"currentColor\"></path><path d=\"M6.15479 7.2395H9.05644\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__c70ed3fbb1 = False
def fn_packages_client_ui_primitives_src_icons__c70ed3fbb1(state, local_t2p_l16072_b211c03ebf_0, local_t2p_l16073_590311416c_1, local_t2p_l16074_4932d63fa2_2, local_t2p_l16075_006d7ca338_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__c70ed3fbb1"
    global _linked_fn_packages_client_ui_primitives_src_icons__c70ed3fbb1, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__c70ed3fbb1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__c70ed3fbb1 = True
    with state._heap.frame(state, (local_t2p_l16072_b211c03ebf_0, local_t2p_l16073_590311416c_1, local_t2p_l16074_4932d63fa2_2, local_t2p_l16075_006d7ca338_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16075_006d7ca338_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M12.5 2.5H3.5C2.94772 2.5 2.5 2.94772 2.5 3.5V12.5C2.5 13.0523 2.94772 13.5 3.5 13.5H12.5C13.0523 13.5 13.5 13.0523 13.5 12.5V3.5C13.5 2.94772 13.0523 2.5 12.5 2.5Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__cbe617ee3b = False
def fn_packages_client_ui_primitives_src_icons__cbe617ee3b(state, local_t2p_l16140_e49e87bc62_0, local_t2p_l16141_735286d545_1, local_t2p_l16142_571d6b9de3_2, local_t2p_l16143_17c2ba724b_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__cbe617ee3b"
    global _linked_fn_packages_client_ui_primitives_src_icons__cbe617ee3b, unit_4b920c75d4e8, unit_978244ecfe9e
    if not _linked_fn_packages_client_ui_primitives_src_icons__cbe617ee3b:
        from harness._translated.units.packages.client.ui_primitives.src.icons.artwork_1f21cb4266.functions import part_2 as unit_4b920c75d4e8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        _linked_fn_packages_client_ui_primitives_src_icons__cbe617ee3b = True
    with state._heap.frame(state, (local_t2p_l16140_e49e87bc62_0, local_t2p_l16141_735286d545_1, local_t2p_l16142_571d6b9de3_2, local_t2p_l16143_17c2ba724b_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16143_17c2ba724b_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _Cell(value_5)
                _roots.operands[-1].append(value_6)
                value_7 = local_t2p_l16140_e49e87bc62_0.get()
                _roots.operands[-1].append(value_7)
                value_8 = _storage._copy_37f69ecb266d05(value_7, False)
                _roots.operands[-1].append(value_8)
                value_9 = _Cell(value_8)
                _roots.operands[-1].append(value_9)
                value_10 = local_t2p_l16141_735286d545_1.get()
                _roots.operands[-1].append(value_10)
                value_11 = _storage._copy_37f69ecb266d05(value_10, False)
                _roots.operands[-1].append(value_11)
                value_12 = _Cell(value_11)
                _roots.operands[-1].append(value_12)
                value_13 = local_t2p_l16143_17c2ba724b_3.get()
                _roots.operands[-1].append(value_13)
                value_14 = _Cell(value_13)
                _roots.operands[-1].append(value_14)
                value_15 = _Cell(0.0)
                _roots.operands[-1].append(value_15)
                value_16 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsArg_82425____f9915042a0(state, value_14, value_15)
                _roots.operands[-1].append(value_16)
                value_17 = _Cell(value_16)
                _roots.operands[-1].append(value_17)
                value_18 = unit_4b920c75d4e8.fn_packages_client_ui_primitives_src_icons__912191e6df(state, value_6, value_9, value_12, value_17)
                _roots.operands[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__58e5f244c4 = False
def fn_packages_client_ui_primitives_src_icons__58e5f244c4(state, local_t2p_l16280_8eac055d16_0, local_t2p_l16281_45db6f7125_1, local_t2p_l16282_7a586140ca_2, local_t2p_l16283_3f1c4a914e_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__58e5f244c4"
    global _linked_fn_packages_client_ui_primitives_src_icons__58e5f244c4, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__58e5f244c4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__58e5f244c4 = True
    with state._heap.frame(state, (local_t2p_l16280_8eac055d16_0, local_t2p_l16281_45db6f7125_1, local_t2p_l16282_7a586140ca_2, local_t2p_l16283_3f1c4a914e_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16283_3f1c4a914e_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M4.9375 5.90295H11.0625\" stroke=\"currentColor\"></path><path d=\"M4.9375 9.02991H8.27841\" stroke=\"currentColor\"></path><path d=\"M12.5 1.32617C13.3039 1.32617 14 1.95171 14 2.77637V7.61328L13 8.68164V2.77637C13 2.55186 12.8007 2.32617 12.5 2.32617H3.5C3.1993 2.32617 3 2.55186 3 2.77637V13.2246C3.00044 13.4489 3.19963 13.6738 3.5 13.6738H8.32812L7.39258 14.6738H3.5C2.69637 14.6738 2.00042 14.0489 2 13.2246V2.77637C2 1.95171 2.69613 1.32617 3.5 1.32617H12.5Z\" fill=\"currentColor\"></path><path d=\"M8.97212 14.3693C9.17511 14.5723 9.37811 14.7753 9.5811 14.9783C9.67012 14.8953 9.75914 14.8123 9.84815 14.7293C11.4505 13.2352 13.0528 11.7411 14.6551 10.247C14.7441 10.164 14.8331 10.081 14.9221 9.99803C14.5989 9.6748 14.2756 9.35157 13.9524 9.02834C13.8694 9.11736 13.7864 9.20637 13.7034 9.29539C12.2093 10.8977 10.7152 12.5 9.22113 14.1023C9.13813 14.1913 9.05513 14.2803 8.97212 14.3693Z\" fill=\"currentColor\"></path><path d=\"M11.6323 13.7841C11.6323 14.0395 11.6323 14.295 11.6323 14.5504C11.6812 14.5523 11.7301 14.5543 11.779 14.5562C12.659 14.5913 13.539 14.6263 14.419 14.6614C14.4679 14.6633 14.5168 14.6653 14.5657 14.6672C14.5657 14.3339 14.5657 14.0006 14.5657 13.6672C14.5168 13.6692 14.4679 13.6711 14.419 13.6731C13.539 13.7081 12.659 13.7432 11.779 13.7783C11.7301 13.7802 11.6812 13.7821 11.6323 13.7841Z\" fill=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__5db1f16c6f = False
def fn_packages_client_ui_primitives_src_icons__5db1f16c6f(state, local_t2p_l16304_87b15f5a64_0, local_t2p_l16305_b679136ca7_1, local_t2p_l16306_02f20f843d_2, local_t2p_l16307_dc19295861_3):
    "Generated function: fn_packages_client_ui_primitives_src_icons__5db1f16c6f"
    global _linked_fn_packages_client_ui_primitives_src_icons__5db1f16c6f, unit_d79bc5f7d0bd, unit_de618a50001c
    if not _linked_fn_packages_client_ui_primitives_src_icons__5db1f16c6f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        _linked_fn_packages_client_ui_primitives_src_icons__5db1f16c6f = True
    with state._heap.frame(state, (local_t2p_l16304_87b15f5a64_0, local_t2p_l16305_b679136ca7_1, local_t2p_l16306_02f20f843d_2, local_t2p_l16307_dc19295861_3,)) as _roots:
        try:
            with _roots.heap.statement_context:
                value_5 = local_t2p_l16307_dc19295861_3.get()
                _roots.operands[-1].append(value_5)
                value_6 = _storage._copy_37f69ecb266d05(value_5, False)
                _roots.operands[-1].append(value_6)
                value_7 = _Cell(value_6)
                _roots.operands[-1].append(value_7)
                value_8 = unit_de618a50001c.fn_t2p_rt_core_ts_jsToString_107032____89a18ad061(state, value_7)
                value_9 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\" stroke-width=\"" + value_8
                value_10 = value_9 + "\"><path d=\"M4.67398 4.25061L1.36094 7.86484C1.29085 7.9413 1.29085 8.05866 1.36094 8.13513L4.67398 11.7494\" stroke=\"currentColor\"></path><path d=\"M11.3262 4.25061L14.6392 7.86484C14.7093 7.9413 14.7093 8.05866 14.6392 8.13513L11.3262 11.7494\" stroke=\"currentColor\"></path><path d=\"M9.56222 3.62573L6.43774 12.3743\" stroke=\"currentColor\"></path></svg>"
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_11,))
                _roots.operands[-1].append(value_12)
                _roots.operands[0].append(value_12)
                return value_12
            return None
        except _Return as returned:
            return returned.value

_linked_fn_packages_client_ui_primitives_src_icons__eef31364d9 = False
def fn_packages_client_ui_primitives_src_icons__eef31364d9(state, local_t2p_l16375_a6a243b82a_0, local_t2p_l16376_c444091873_1, local_t2p_l16377_caaf82516c_2):
    "Generated function: fn_packages_client_ui_primitives_src_icons__eef31364d9"
    global _linked_fn_packages_client_ui_primitives_src_icons__eef31364d9, unit_d79bc5f7d0bd
    if not _linked_fn_packages_client_ui_primitives_src_icons__eef31364d9:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn_packages_client_ui_primitives_src_icons__eef31364d9 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_4 = "<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 16 16\" fill=\"none\"><path d=\"M10.9999 8C10.9999 6.89543 10.1046 6 9 6H4.5V5H9C10.6568 5 11.9999 6.34315 11.9999 8C11.9999 9.65685 10.6568 11 9 11H6.20703L6.85351 11.6465L6.14648 12.3535L4.64652 10.8536C4.45126 10.6583 4.45126 10.3417 4.64652 10.1464L6.14648 8.64648L6.85351 9.35352L6.20703 10H9C10.1046 10 10.9999 9.10457 10.9999 8Z\" fill=\"currentColor\"></path><path d=\"M2 15H1V1H2V15Z\" fill=\"currentColor\"></path><path d=\"M15 15H14V1H15V15Z\" fill=\"currentColor\"></path></svg>"
            value_5 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_680____f07cc2648b(4, (value_4,))
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l16375_a6a243b82a_0, local_t2p_l16376_c444091873_1, local_t2p_l16377_caaf82516c_2, _leaf_result))
