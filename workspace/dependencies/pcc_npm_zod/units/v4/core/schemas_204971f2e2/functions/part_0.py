# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2 = False
def fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2(state, local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2, unit_a3f5c78ce292, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_55840b1fa2 = True
    with state._heap.frame(state, (local_t2p_l49_dfa465f779_0, local_t2p_l50_a93244f920_1, local_t2p_l51_495981ac44_2, local_t2p_l52_4223434bf1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_5 = local_t2p_l52_4223434bf1_3.get()
                        local_t2p_l53_5fc9cb59f5_5 = value_5
                        _roots.scopes[-1].append(local_t2p_l53_5fc9cb59f5_5)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_7 = local_t2p_l53_5fc9cb59f5_5
                        value_8 = _Cell(value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = "replace"
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_8, value_11)
                        _stmt_stack[-1].append(value_12)
                        local_t2p_l54_0591951947_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l54_0591951947_12)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l53_5fc9cb59f5_5
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = local_t2p_l54_0591951947_12
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_15, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l55_88de113ff7_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l55_88de113ff7_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_20 = local_t2p_l55_88de113ff7_18
                    value_21 = _Cell(value_20)
                    _stmt_stack[-1].append(value_21)
                    value_22 = local_t2p_l53_5fc9cb59f5_5
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l54_0591951947_12
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_26 = state.global____npm_cache_packages_e149b34141797f1bdf_1512b1977b.get()
                            _stmt_stack[-1].append(value_26)
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = _Cell("asciiTabOrNewline")
                            _stmt_stack[-1].append(value_28)
                            value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_27, value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = _Cell(value_29)
                            _stmt_stack[-1].append(value_30)
                            value_31 = ""
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _roots.keep(_Vector([value_30, value_33], 2))
                            local_t2p_l56_3eec12e389_34 = _roots.bind(_Cell(value_34))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l56_3eec12e389_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_21, value_23, value_25, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
                _roots.operands[0].append(value_40)
                return value_40
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_41)
                return value_41
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef(state, local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e1374d1ef = True
    with state._heap.frame(state, (local_t2p_l518_0660c091ee_0, local_t2p_l519_8cffd8b1b1_1, local_t2p_l520_24a0ed1c81_2, local_t2p_l521_fb7dbd9e24_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("map")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(False)
                _stmt_stack[-1].append(value_6)
                value_7 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_5, value_6)
                _stmt_stack[-1].append(value_7)
                local_t2p_l522_60f1e343f3_7 = _roots.bind(_Cell(value_7))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l522_60f1e343f3_7.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell("Map")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                with _roots.heap.scope_context:
                    try:
                        value_15 = _Vector([], 0)
                        local_t2p_l523_dc52ff6926_15 = _roots.bind(_Cell(value_15))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_17 = _roots.keep(local_t2p_l523_dc52ff6926_15)
                    value_18 = value_17
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_14, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_10, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_23 = local_t2p_l521_fb7dbd9e24_3.get()
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _Cell("options")
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_24, value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = _Cell(value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_27)
                        _stmt_stack[-1].append(value_28)
                        local_t2p_l524_fe15ee999e_28 = _roots.bind(_Cell(value_28))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l524_fe15ee999e_28.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = _Cell(0.0)
                        _stmt_stack[-1].append(value_32)
                        value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_31, value_32)
                        local_t2p_l525_a3d70e171d_33 = value_33
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_35 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_37 = local_t2p_l525_a3d70e171d_33
                                            value_38 = value_37 >= 0.0
                                            value_39 = value_38
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_39:
                                            break
                                        try:
                                            def value_40():
                                                nonlocal local_t2p_l525_a3d70e171d_33
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_41 = local_t2p_l524_fe15ee999e_28.get()
                                                        _stmt_stack[-1].append(value_41)
                                                        value_42 = _Cell(value_41)
                                                        _stmt_stack[-1].append(value_42)
                                                        value_43 = local_t2p_l525_a3d70e171d_33
                                                        value_44 = _Cell(value_43)
                                                        _stmt_stack[-1].append(value_44)
                                                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_42, value_44)
                                                        _stmt_stack[-1].append(value_45)
                                                        local_t2p_l526_573d1a5220_45 = _roots.bind(_Cell(value_45))
                                                    with _roots.heap.statement_context:
                                                        value_47 = _Cell("values")
                                                        _stmt_stack[-1].append(value_47)
                                                        value_48 = _Cell(False)
                                                        _stmt_stack[-1].append(value_48)
                                                        value_49 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_47, value_48)
                                                        _stmt_stack[-1].append(value_49)
                                                        local_t2p_l527_e0c5459c24_49 = value_49
                                                        _roots.scopes[-1].append(local_t2p_l527_e0c5459c24_49)
                                                    with _roots.heap.statement_context:
                                                        value_51 = local_t2p_l527_e0c5459c24_49
                                                        value_52 = _Cell(value_51)
                                                        _stmt_stack[-1].append(value_52)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_53 = local_t2p_l526_573d1a5220_45.get()
                                                                _stmt_stack[-1].append(value_53)
                                                                value_54 = _Cell(value_53)
                                                                _stmt_stack[-1].append(value_54)
                                                                value_55 = _Cell("_zod")
                                                                _stmt_stack[-1].append(value_55)
                                                                value_56 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_54, value_55)
                                                                _stmt_stack[-1].append(value_56)
                                                                value_57 = _Cell(value_56)
                                                                _stmt_stack[-1].append(value_57)
                                                                value_58 = _Cell("propValues")
                                                                _stmt_stack[-1].append(value_58)
                                                                value_59 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_57, value_58)
                                                                _stmt_stack[-1].append(value_59)
                                                                local_t2p_l528_c499f3437c_59 = value_59
                                                                _roots.scopes[-1].append(local_t2p_l528_c499f3437c_59)
                                                            value_61 = local_t2p_l528_c499f3437c_59
                                                            value_62 = value_61.tag
                                                            value_63 = value_62 == 0
                                                            value_64 = value_63
                                                            if not value_63:
                                                                value_65 = local_t2p_l528_c499f3437c_59
                                                                value_66 = value_65.tag
                                                                value_67 = value_66 == 1
                                                                value_64 = value_67
                                                            if value_64:
                                                                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                _stmt_stack[-1].append(value_69)
                                                                value_68 = value_69
                                                            else:
                                                                value_70 = local_t2p_l528_c499f3437c_59
                                                                value_71 = _Cell(value_70)
                                                                _stmt_stack[-1].append(value_71)
                                                                value_72 = local_t2p_l521_fb7dbd9e24_3.get()
                                                                _stmt_stack[-1].append(value_72)
                                                                value_73 = _Cell(value_72)
                                                                _stmt_stack[-1].append(value_73)
                                                                value_74 = _Cell("discriminator")
                                                                _stmt_stack[-1].append(value_74)
                                                                value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                                                _stmt_stack[-1].append(value_75)
                                                                value_76 = _Cell(value_75)
                                                                _stmt_stack[-1].append(value_76)
                                                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_71, value_76)
                                                                _stmt_stack[-1].append(value_77)
                                                                value_68 = value_77
                                                            value_78 = _roots.keep(value_68)
                                                        value_79 = _Cell(value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        value_80 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_52, value_79)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_81 = local_t2p_l527_e0c5459c24_49
                                                                value_82 = _Cell(value_81)
                                                                _stmt_stack[-1].append(value_82)
                                                                value_83 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_82)
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                                                                value_86 = not (value_85)
                                                                value_87 = value_86
                                                                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_87,))
                                                                _stmt_stack[-1].append(value_88)
                                                                local_t2p_l529_e1ecbfe862_88 = value_88
                                                                _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_88)
                                                            value_90 = local_t2p_l529_e1ecbfe862_88
                                                            value_91 = _Cell(value_90)
                                                            _stmt_stack[-1].append(value_91)
                                                            value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                                                            if value_92:
                                                                value_94 = local_t2p_l529_e1ecbfe862_88
                                                                value_93 = value_94
                                                            else:
                                                                value_95 = local_t2p_l527_e0c5459c24_49
                                                                value_96 = _Cell(value_95)
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = _Cell(value_97)
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = _Cell("size")
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                                                                _stmt_stack[-1].append(value_100)
                                                                value_101 = _Cell(value_100)
                                                                _stmt_stack[-1].append(value_101)
                                                                value_102 = 0.0
                                                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_102,))
                                                                _stmt_stack[-1].append(value_103)
                                                                value_104 = _Cell(value_103)
                                                                _stmt_stack[-1].append(value_104)
                                                                value_105 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_101, value_104)
                                                                value_106 = value_105
                                                                value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_106,))
                                                                _stmt_stack[-1].append(value_107)
                                                                value_93 = value_107
                                                            value_108 = _roots.keep(value_93)
                                                        value_109 = _Cell(value_108)
                                                        _stmt_stack[-1].append(value_109)
                                                        value_110 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_109)
                                                        if value_110:
                                                            with _roots.heap.statement_context:
                                                                value_111 = _Cell("Error")
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = _Cell(True)
                                                                _stmt_stack[-1].append(value_112)
                                                                value_113 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_111, value_112)
                                                                _stmt_stack[-1].append(value_113)
                                                                value_114 = _Cell(value_113)
                                                                _stmt_stack[-1].append(value_114)
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_115 = "Invalid discriminated union option at index \""
                                                                        value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                                                                        _stmt_stack[-1].append(value_116)
                                                                        value_117 = _Cell(value_116)
                                                                        _stmt_stack[-1].append(value_117)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_118 = local_t2p_l521_fb7dbd9e24_3.get()
                                                                                _stmt_stack[-1].append(value_118)
                                                                                value_119 = _Cell(value_118)
                                                                                _stmt_stack[-1].append(value_119)
                                                                                value_120 = _Cell("options")
                                                                                _stmt_stack[-1].append(value_120)
                                                                                value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                                                                                _stmt_stack[-1].append(value_121)
                                                                                local_t2p_l530_ba9203539e_121 = value_121
                                                                                _roots.scopes[-1].append(local_t2p_l530_ba9203539e_121)
                                                                            with _roots.heap.statement_context:
                                                                                value_123 = local_t2p_l530_ba9203539e_121
                                                                                value_124 = _Cell(value_123)
                                                                                _stmt_stack[-1].append(value_124)
                                                                                value_125 = "indexOf"
                                                                                value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                                                                                _stmt_stack[-1].append(value_126)
                                                                                value_127 = _Cell(value_126)
                                                                                _stmt_stack[-1].append(value_127)
                                                                                value_128 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_124, value_127)
                                                                                _stmt_stack[-1].append(value_128)
                                                                                local_t2p_l531_fc838e851f_128 = value_128
                                                                                _roots.scopes[-1].append(local_t2p_l531_fc838e851f_128)
                                                                            with _roots.heap.statement_context:
                                                                                value_130 = local_t2p_l530_ba9203539e_121
                                                                                value_131 = _Cell(value_130)
                                                                                _stmt_stack[-1].append(value_131)
                                                                                value_132 = local_t2p_l531_fc838e851f_128
                                                                                value_133 = _Cell(value_132)
                                                                                _stmt_stack[-1].append(value_133)
                                                                                value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_131, value_133)
                                                                                _stmt_stack[-1].append(value_134)
                                                                                local_t2p_l532_691e756ac2_134 = value_134
                                                                                _roots.scopes[-1].append(local_t2p_l532_691e756ac2_134)
                                                                            value_136 = local_t2p_l532_691e756ac2_134
                                                                            value_137 = _Cell(value_136)
                                                                            _stmt_stack[-1].append(value_137)
                                                                            value_138 = local_t2p_l530_ba9203539e_121
                                                                            value_139 = _Cell(value_138)
                                                                            _stmt_stack[-1].append(value_139)
                                                                            value_140 = local_t2p_l531_fc838e851f_128
                                                                            value_141 = _Cell(value_140)
                                                                            _stmt_stack[-1].append(value_141)
                                                                            with _roots.heap.scope_context:
                                                                                try:
                                                                                    value_142 = local_t2p_l526_573d1a5220_45.get()
                                                                                    value_143 = _Cell(value_142)
                                                                                    value_144 = _Vector([value_143], 1)
                                                                                    local_t2p_l533_ecda6dd5e5_144 = _roots.bind(_Cell(value_144))
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                value_146 = _roots.keep(local_t2p_l533_ecda6dd5e5_144)
                                                                                value_147 = value_146
                                                                            value_148 = _Cell(value_147)
                                                                            _stmt_stack[-1].append(value_148)
                                                                            value_149 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_137, value_139, value_141, value_148)
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = value_149
                                                                        value_151 = _Cell(value_150)
                                                                        _stmt_stack[-1].append(value_151)
                                                                        value_152 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_151)
                                                                        _stmt_stack[-1].append(value_152)
                                                                        value_153 = _Cell(value_152)
                                                                        _stmt_stack[-1].append(value_153)
                                                                        value_154 = "\""
                                                                        value_155 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_154,))
                                                                        _stmt_stack[-1].append(value_155)
                                                                        value_156 = _Cell(value_155)
                                                                        _stmt_stack[-1].append(value_156)
                                                                        value_157 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_153, value_156)
                                                                        _stmt_stack[-1].append(value_157)
                                                                        value_158 = _Cell(value_157)
                                                                        _stmt_stack[-1].append(value_158)
                                                                        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_117, value_158)
                                                                        _stmt_stack[-1].append(value_159)
                                                                        value_160 = _Cell(value_159)
                                                                        _stmt_stack[-1].append(value_160)
                                                                        value_161 = _roots.keep(_Vector([value_160], 1))
                                                                        local_t2p_l534_4bfc2a95c8_161 = _roots.bind(_Cell(value_161))
                                                                    value_163 = _roots.keep(local_t2p_l534_4bfc2a95c8_161)
                                                                    value_164 = value_163
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_114, value_165)
                                                                _stmt_stack[-1].append(value_166)
                                                                raise _Thrown("_exception_e18b50ad06c684", value_166, True)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_167 = local_t2p_l527_e0c5459c24_49
                                                                value_168 = _Cell(value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                value_169 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_168)
                                                                _stmt_stack[-1].append(value_169)
                                                                value_170 = _Cell(value_169)
                                                                _stmt_stack[-1].append(value_170)
                                                                value_171 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_170)
                                                                _stmt_stack[-1].append(value_171)
                                                                local_t2p_l535_ce7ac7303c_171 = _roots.bind(_Cell(value_171))
                                                            with _roots.heap.statement_context:
                                                                value_173 = local_t2p_l535_ce7ac7303c_171.get()
                                                                _stmt_stack[-1].append(value_173)
                                                                value_174 = _Cell(value_173)
                                                                _stmt_stack[-1].append(value_174)
                                                                value_175 = _Cell(0.0)
                                                                _stmt_stack[-1].append(value_175)
                                                                value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_174, value_175)
                                                                local_t2p_l536_9efe786c56_176 = value_176
                                                            with _roots.heap.statement_context:
                                                                value_178 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            while True:
                                                                                try:
                                                                                    value_180 = local_t2p_l536_9efe786c56_176
                                                                                    value_181 = value_180 >= 0.0
                                                                                    value_182 = value_181
                                                                                finally:
                                                                                    if _stmt_heap.tables:
                                                                                        _stmt_heap.work += 1
                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                            _stmt_heap.collect()
                                                                                if not value_182:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_183 = local_t2p_l535_ce7ac7303c_171.get()
                                                                                            _stmt_stack[-1].append(value_183)
                                                                                            value_184 = _Cell(value_183)
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            value_185 = local_t2p_l536_9efe786c56_176
                                                                                            value_186 = _Cell(value_185)
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_184, value_186)
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            local_t2p_l537_b6bbef3564_187 = _roots.bind(_Cell(value_187))
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_189():
                                                                                                nonlocal local_t2p_l525_a3d70e171d_33, local_t2p_l536_9efe786c56_176
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_190 = local_t2p_l522_60f1e343f3_7.get()
                                                                                                        _stmt_stack[-1].append(value_190)
                                                                                                        value_191 = _Cell(value_190)
                                                                                                        _stmt_stack[-1].append(value_191)
                                                                                                        value_192 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_191)
                                                                                                        _stmt_stack[-1].append(value_192)
                                                                                                        local_t2p_l538_5b7157ca52_192 = value_192
                                                                                                        _roots.scopes[-1].append(local_t2p_l538_5b7157ca52_192)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_194 = local_t2p_l538_5b7157ca52_192
                                                                                                        value_195 = _Cell(value_194)
                                                                                                        _stmt_stack[-1].append(value_195)
                                                                                                        value_196 = "has"
                                                                                                        value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_196,))
                                                                                                        _stmt_stack[-1].append(value_197)
                                                                                                        value_198 = _Cell(value_197)
                                                                                                        _stmt_stack[-1].append(value_198)
                                                                                                        value_199 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_195, value_198)
                                                                                                        _stmt_stack[-1].append(value_199)
                                                                                                        local_t2p_l539_8d81df9e6d_199 = value_199
                                                                                                        _roots.scopes[-1].append(local_t2p_l539_8d81df9e6d_199)
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_201 = local_t2p_l538_5b7157ca52_192
                                                                                                        value_202 = _Cell(value_201)
                                                                                                        _stmt_stack[-1].append(value_202)
                                                                                                        value_203 = local_t2p_l539_8d81df9e6d_199
                                                                                                        value_204 = _Cell(value_203)
                                                                                                        _stmt_stack[-1].append(value_204)
                                                                                                        value_205 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_202, value_204)
                                                                                                        _stmt_stack[-1].append(value_205)
                                                                                                        local_t2p_l540_bee0969299_205 = value_205
                                                                                                        _roots.scopes[-1].append(local_t2p_l540_bee0969299_205)
                                                                                                    value_207 = local_t2p_l540_bee0969299_205
                                                                                                    value_208 = _Cell(value_207)
                                                                                                    _stmt_stack[-1].append(value_208)
                                                                                                    value_209 = local_t2p_l538_5b7157ca52_192
                                                                                                    value_210 = _Cell(value_209)
                                                                                                    _stmt_stack[-1].append(value_210)
                                                                                                    value_211 = local_t2p_l539_8d81df9e6d_199
                                                                                                    value_212 = _Cell(value_211)
                                                                                                    _stmt_stack[-1].append(value_212)
                                                                                                    with _roots.heap.scope_context:
                                                                                                        try:
                                                                                                            value_213 = local_t2p_l537_b6bbef3564_187.get()
                                                                                                            value_214 = _Cell(value_213)
                                                                                                            value_215 = _Vector([value_214], 1)
                                                                                                            local_t2p_l541_21c83f85b0_215 = _roots.bind(_Cell(value_215))
                                                                                                        finally:
                                                                                                            if _stmt_heap.tables:
                                                                                                                _stmt_heap.work += 1
                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                    _stmt_heap.collect()
                                                                                                        value_217 = _roots.keep(local_t2p_l541_21c83f85b0_215)
                                                                                                        value_218 = value_217
                                                                                                    value_219 = _Cell(value_218)
                                                                                                    _stmt_stack[-1].append(value_219)
                                                                                                    value_220 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_208, value_210, value_212, value_219)
                                                                                                    _stmt_stack[-1].append(value_220)
                                                                                                    value_221 = value_220
                                                                                                return value_221
                                                                                            value_222 = _roots.keep(value_189())
                                                                                            value_223 = _Cell(value_222)
                                                                                            _stmt_stack[-1].append(value_223)
                                                                                            value_224 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_223)
                                                                                            if value_224:
                                                                                                def value_225():
                                                                                                    nonlocal local_t2p_l525_a3d70e171d_33, local_t2p_l536_9efe786c56_176
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_226 = local_t2p_l537_b6bbef3564_187.get()
                                                                                                        _stmt_stack[-1].append(value_226)
                                                                                                        value_227 = _Cell(value_226)
                                                                                                        _stmt_stack[-1].append(value_227)
                                                                                                        value_228 = _Cell("undefined")
                                                                                                        _stmt_stack[-1].append(value_228)
                                                                                                        value_229 = _Cell(True)
                                                                                                        _stmt_stack[-1].append(value_229)
                                                                                                        value_230 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_228, value_229)
                                                                                                        _stmt_stack[-1].append(value_230)
                                                                                                        value_231 = _Cell(value_230)
                                                                                                        _stmt_stack[-1].append(value_231)
                                                                                                        value_232 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_227, value_231)
                                                                                                        value_233 = not (value_232)
                                                                                                        value_234 = value_233
                                                                                                        value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_234,))
                                                                                                        _stmt_stack[-1].append(value_235)
                                                                                                        value_236 = _Cell(value_235)
                                                                                                        _stmt_stack[-1].append(value_236)
                                                                                                        value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_236)
                                                                                                        if value_237:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_238 = _Cell("Error")
                                                                                                                _stmt_stack[-1].append(value_238)
                                                                                                                value_239 = _Cell(True)
                                                                                                                _stmt_stack[-1].append(value_239)
                                                                                                                value_240 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_238, value_239)
                                                                                                                _stmt_stack[-1].append(value_240)
                                                                                                                value_241 = _Cell(value_240)
                                                                                                                _stmt_stack[-1].append(value_241)
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_242 = "Duplicate discriminator value \""
                                                                                                                        value_243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_242,))
                                                                                                                        _stmt_stack[-1].append(value_243)
                                                                                                                        value_244 = _Cell(value_243)
                                                                                                                        _stmt_stack[-1].append(value_244)
                                                                                                                        value_245 = _Cell("String")
                                                                                                                        _stmt_stack[-1].append(value_245)
                                                                                                                        value_246 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_246)
                                                                                                                        value_247 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_245, value_246)
                                                                                                                        _stmt_stack[-1].append(value_247)
                                                                                                                        value_248 = _Cell(value_247)
                                                                                                                        _stmt_stack[-1].append(value_248)
                                                                                                                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                        _stmt_stack[-1].append(value_249)
                                                                                                                        value_250 = _Cell(value_249)
                                                                                                                        _stmt_stack[-1].append(value_250)
                                                                                                                        with _roots.heap.scope_context:
                                                                                                                            try:
                                                                                                                                value_251 = local_t2p_l537_b6bbef3564_187.get()
                                                                                                                                value_252 = _Cell(value_251)
                                                                                                                                value_253 = _Vector([value_252], 1)
                                                                                                                                local_t2p_l542_38d677de85_253 = _roots.bind(_Cell(value_253))
                                                                                                                            finally:
                                                                                                                                if _stmt_heap.tables:
                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                        _stmt_heap.collect()
                                                                                                                            value_255 = _roots.keep(local_t2p_l542_38d677de85_253)
                                                                                                                            value_256 = value_255
                                                                                                                        value_257 = _Cell(value_256)
                                                                                                                        _stmt_stack[-1].append(value_257)
                                                                                                                        value_258 = _Cell("String")
                                                                                                                        _stmt_stack[-1].append(value_258)
                                                                                                                        value_259 = _Cell(True)
                                                                                                                        _stmt_stack[-1].append(value_259)
                                                                                                                        value_260 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_248, value_250, value_257, value_258, value_259)
                                                                                                                        _stmt_stack[-1].append(value_260)
                                                                                                                        value_261 = _Cell(value_260)
                                                                                                                        _stmt_stack[-1].append(value_261)
                                                                                                                        value_262 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_261)
                                                                                                                        _stmt_stack[-1].append(value_262)
                                                                                                                        value_263 = _Cell(value_262)
                                                                                                                        _stmt_stack[-1].append(value_263)
                                                                                                                        value_264 = "\""
                                                                                                                        value_265 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_264,))
                                                                                                                        _stmt_stack[-1].append(value_265)
                                                                                                                        value_266 = _Cell(value_265)
                                                                                                                        _stmt_stack[-1].append(value_266)
                                                                                                                        value_267 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_263, value_266)
                                                                                                                        _stmt_stack[-1].append(value_267)
                                                                                                                        value_268 = _Cell(value_267)
                                                                                                                        _stmt_stack[-1].append(value_268)
                                                                                                                        value_269 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_244, value_268)
                                                                                                                        _stmt_stack[-1].append(value_269)
                                                                                                                        value_270 = _Cell(value_269)
                                                                                                                        _stmt_stack[-1].append(value_270)
                                                                                                                        value_271 = _roots.keep(_Vector([value_270], 1))
                                                                                                                        local_t2p_l543_2f6cc98940_271 = _roots.bind(_Cell(value_271))
                                                                                                                    value_273 = _roots.keep(local_t2p_l543_2f6cc98940_271)
                                                                                                                    value_274 = value_273
                                                                                                                value_275 = _Cell(value_274)
                                                                                                                _stmt_stack[-1].append(value_275)
                                                                                                                value_276 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_241, value_275)
                                                                                                                _stmt_stack[-1].append(value_276)
                                                                                                                raise _Thrown("_exception_e18b50ad06c684", value_276, True)
                                                                                                        else:
                                                                                                            pass
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_277 = local_t2p_l522_60f1e343f3_7.get()
                                                                                                                _stmt_stack[-1].append(value_277)
                                                                                                                value_278 = _Cell(value_277)
                                                                                                                _stmt_stack[-1].append(value_278)
                                                                                                                value_279 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_278)
                                                                                                                _stmt_stack[-1].append(value_279)
                                                                                                                local_t2p_l544_4bfd037262_279 = value_279
                                                                                                                _roots.scopes[-1].append(local_t2p_l544_4bfd037262_279)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_281 = local_t2p_l544_4bfd037262_279
                                                                                                                value_282 = _Cell(value_281)
                                                                                                                _stmt_stack[-1].append(value_282)
                                                                                                                value_283 = "set"
                                                                                                                value_284 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_283,))
                                                                                                                _stmt_stack[-1].append(value_284)
                                                                                                                value_285 = _Cell(value_284)
                                                                                                                _stmt_stack[-1].append(value_285)
                                                                                                                value_286 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_282, value_285)
                                                                                                                _stmt_stack[-1].append(value_286)
                                                                                                                local_t2p_l545_923cc8f8e1_286 = value_286
                                                                                                                _roots.scopes[-1].append(local_t2p_l545_923cc8f8e1_286)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_288 = local_t2p_l544_4bfd037262_279
                                                                                                                value_289 = _Cell(value_288)
                                                                                                                _stmt_stack[-1].append(value_289)
                                                                                                                value_290 = local_t2p_l545_923cc8f8e1_286
                                                                                                                value_291 = _Cell(value_290)
                                                                                                                _stmt_stack[-1].append(value_291)
                                                                                                                value_292 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_289, value_291)
                                                                                                                _stmt_stack[-1].append(value_292)
                                                                                                                local_t2p_l546_a6850d7b55_292 = value_292
                                                                                                                _roots.scopes[-1].append(local_t2p_l546_a6850d7b55_292)
                                                                                                            value_294 = local_t2p_l546_a6850d7b55_292
                                                                                                            value_295 = _Cell(value_294)
                                                                                                            _stmt_stack[-1].append(value_295)
                                                                                                            value_296 = local_t2p_l544_4bfd037262_279
                                                                                                            value_297 = _Cell(value_296)
                                                                                                            _stmt_stack[-1].append(value_297)
                                                                                                            value_298 = local_t2p_l545_923cc8f8e1_286
                                                                                                            value_299 = _Cell(value_298)
                                                                                                            _stmt_stack[-1].append(value_299)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_300 = local_t2p_l537_b6bbef3564_187.get()
                                                                                                                    value_301 = _Cell(value_300)
                                                                                                                    value_302 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                                                                    value_303 = _Cell(value_302)
                                                                                                                    value_304 = _Vector([value_301, value_303], 2)
                                                                                                                    local_t2p_l547_9596fa1b52_304 = _roots.bind(_Cell(value_304))
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                value_306 = _roots.keep(local_t2p_l547_9596fa1b52_304)
                                                                                                                value_307 = value_306
                                                                                                            value_308 = _Cell(value_307)
                                                                                                            _stmt_stack[-1].append(value_308)
                                                                                                            value_309 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_295, value_297, value_299, value_308)
                                                                                                            _stmt_stack[-1].append(value_309)
                                                                                                            value_310 = value_309
                                                                                                value_225()
                                                                                            else:
                                                                                                def value_311():
                                                                                                    nonlocal local_t2p_l525_a3d70e171d_33, local_t2p_l536_9efe786c56_176
                                                                                                    with _roots.heap.statement_context:
                                                                                                        with _roots.heap.scope_context:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_312 = local_t2p_l522_60f1e343f3_7.get()
                                                                                                                _stmt_stack[-1].append(value_312)
                                                                                                                value_313 = _Cell(value_312)
                                                                                                                _stmt_stack[-1].append(value_313)
                                                                                                                value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                                                                                                                _stmt_stack[-1].append(value_314)
                                                                                                                local_t2p_l548_ea772ff224_314 = value_314
                                                                                                                _roots.scopes[-1].append(local_t2p_l548_ea772ff224_314)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_316 = local_t2p_l548_ea772ff224_314
                                                                                                                value_317 = _Cell(value_316)
                                                                                                                _stmt_stack[-1].append(value_317)
                                                                                                                value_318 = "set"
                                                                                                                value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                                                                                                                _stmt_stack[-1].append(value_319)
                                                                                                                value_320 = _Cell(value_319)
                                                                                                                _stmt_stack[-1].append(value_320)
                                                                                                                value_321 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_317, value_320)
                                                                                                                _stmt_stack[-1].append(value_321)
                                                                                                                local_t2p_l549_ee579b0f4e_321 = value_321
                                                                                                                _roots.scopes[-1].append(local_t2p_l549_ee579b0f4e_321)
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_323 = local_t2p_l548_ea772ff224_314
                                                                                                                value_324 = _Cell(value_323)
                                                                                                                _stmt_stack[-1].append(value_324)
                                                                                                                value_325 = local_t2p_l549_ee579b0f4e_321
                                                                                                                value_326 = _Cell(value_325)
                                                                                                                _stmt_stack[-1].append(value_326)
                                                                                                                value_327 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_324, value_326)
                                                                                                                _stmt_stack[-1].append(value_327)
                                                                                                                local_t2p_l550_f2642d36b1_327 = value_327
                                                                                                                _roots.scopes[-1].append(local_t2p_l550_f2642d36b1_327)
                                                                                                            value_329 = local_t2p_l550_f2642d36b1_327
                                                                                                            value_330 = _Cell(value_329)
                                                                                                            _stmt_stack[-1].append(value_330)
                                                                                                            value_331 = local_t2p_l548_ea772ff224_314
                                                                                                            value_332 = _Cell(value_331)
                                                                                                            _stmt_stack[-1].append(value_332)
                                                                                                            value_333 = local_t2p_l549_ee579b0f4e_321
                                                                                                            value_334 = _Cell(value_333)
                                                                                                            _stmt_stack[-1].append(value_334)
                                                                                                            with _roots.heap.scope_context:
                                                                                                                try:
                                                                                                                    value_335 = local_t2p_l537_b6bbef3564_187.get()
                                                                                                                    value_336 = _Cell(value_335)
                                                                                                                    value_337 = local_t2p_l526_573d1a5220_45.get()
                                                                                                                    value_338 = _Cell(value_337)
                                                                                                                    value_339 = _Vector([value_336, value_338], 2)
                                                                                                                    local_t2p_l551_4aa9d21e64_339 = _roots.bind(_Cell(value_339))
                                                                                                                finally:
                                                                                                                    if _stmt_heap.tables:
                                                                                                                        _stmt_heap.work += 1
                                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                            _stmt_heap.collect()
                                                                                                                value_341 = _roots.keep(local_t2p_l551_4aa9d21e64_339)
                                                                                                                value_342 = value_341
                                                                                                            value_343 = _Cell(value_342)
                                                                                                            _stmt_stack[-1].append(value_343)
                                                                                                            value_344 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_330, value_332, value_334, value_343)
                                                                                                            _stmt_stack[-1].append(value_344)
                                                                                                            value_345 = value_344
                                                                                                value_311()
                                                                                except _Continue:
                                                                                    pass
                                                                                except _Break:
                                                                                    break
                                                                                try:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_346 = local_t2p_l535_ce7ac7303c_171.get()
                                                                                        _stmt_stack[-1].append(value_346)
                                                                                        value_347 = _Cell(value_346)
                                                                                        _stmt_stack[-1].append(value_347)
                                                                                        value_348 = local_t2p_l536_9efe786c56_176
                                                                                        value_349 = value_348 + 1.0
                                                                                        value_350 = _Cell(value_349)
                                                                                        _stmt_stack[-1].append(value_350)
                                                                                        value_351 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_347, value_350)
                                                                                        local_t2p_l536_9efe786c56_176 = value_351
                                                                                except _Continue:
                                                                                    continue
                                                                                except _Break:
                                                                                    break
                                                                    except _Thrown as value_179:
                                                                        if value_179.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l552_26016538c9_351 = _roots.bind(_Cell(value_179.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_353 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_355():
                                                                                                nonlocal local_t2p_l525_a3d70e171d_33, local_t2p_l536_9efe786c56_176
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_356 = local_t2p_l535_ce7ac7303c_171.get()
                                                                                                    _stmt_stack[-1].append(value_356)
                                                                                                    value_357 = _Cell(value_356)
                                                                                                    _stmt_stack[-1].append(value_357)
                                                                                                    value_358 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_357)
                                                                                            value_355()
                                                                                        except _Thrown as value_354:
                                                                                            if value_354.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l553_2a47907632_358 = _roots.bind(_Cell(value_354.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_354:
                                                                                        value_353 = value_354
                                                                                    if not isinstance(value_353, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_353):
                                                                                                pass
                                                                                        except BaseException as value_354:
                                                                                            value_353 = value_354
                                                                                    if value_353 is not None:
                                                                                        raise value_353
                                                                                with _roots.heap.statement_context:
                                                                                    value_360 = local_t2p_l552_26016538c9_351.get()
                                                                                    _stmt_stack[-1].append(value_360)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_360, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_179:
                                                                    value_178 = value_179
                                                                if not isinstance(value_178, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_178):
                                                                            with _roots.heap.statement_context:
                                                                                value_361 = local_t2p_l535_ce7ac7303c_171.get()
                                                                                _stmt_stack[-1].append(value_361)
                                                                                value_362 = _Cell(value_361)
                                                                                _stmt_stack[-1].append(value_362)
                                                                                value_363 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_362)
                                                                    except BaseException as value_179:
                                                                        value_178 = value_179
                                                                if value_178 is not None:
                                                                    raise value_178
                                            value_40()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_364():
                                                nonlocal local_t2p_l525_a3d70e171d_33
                                                _stmt_stack.append([])
                                                try:
                                                    value_365 = local_t2p_l524_fe15ee999e_28.get()
                                                    _stmt_stack[-1].append(value_365)
                                                    value_366 = _Cell(value_365)
                                                    _stmt_stack[-1].append(value_366)
                                                    value_367 = local_t2p_l525_a3d70e171d_33
                                                    value_368 = value_367 + 1.0
                                                    value_369 = _Cell(value_368)
                                                    _stmt_stack[-1].append(value_369)
                                                    value_370 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_366, value_369)
                                                    local_t2p_l525_a3d70e171d_33 = value_370
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_364()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_36:
                                if value_36.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l554_0f472eb6b2_370 = _roots.bind(_Cell(value_36.value))
                                        with _roots.heap.statement_context:
                                            value_372 = None
                                            try:
                                                try:
                                                    def value_374():
                                                        nonlocal local_t2p_l525_a3d70e171d_33
                                                        with _roots.heap.statement_context:
                                                            value_375 = local_t2p_l524_fe15ee999e_28.get()
                                                            _stmt_stack[-1].append(value_375)
                                                            value_376 = _Cell(value_375)
                                                            _stmt_stack[-1].append(value_376)
                                                            value_377 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_376)
                                                    value_374()
                                                except _Thrown as value_373:
                                                    if value_373.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l555_dfdcbc3755_377 = _roots.bind(_Cell(value_373.value))
                                                    else:
                                                        raise
                                            except BaseException as value_373:
                                                value_372 = value_373
                                            if not isinstance(value_372, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_372):
                                                        pass
                                                except BaseException as value_373:
                                                    value_372 = value_373
                                            if value_372 is not None:
                                                raise value_372
                                        _stmt_stack.append([])
                                        try:
                                            value_379 = local_t2p_l554_0f472eb6b2_370.get()
                                            _stmt_stack[-1].append(value_379)
                                            raise _Thrown("_exception_e18b50ad06c684", value_379, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_36:
                            value_35 = value_36
                        if not isinstance(value_35, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_35):
                                    _stmt_stack.append([])
                                    try:
                                        value_380 = local_t2p_l524_fe15ee999e_28.get()
                                        _stmt_stack[-1].append(value_380)
                                        value_381 = _Cell(value_380)
                                        _stmt_stack[-1].append(value_381)
                                        value_382 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_381)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_36:
                                value_35 = value_36
                        if value_35 is not None:
                            raise value_35
            _stmt_stack.append([])
            try:
                value_383 = local_t2p_l522_60f1e343f3_7.get()
                _stmt_stack[-1].append(value_383)
                value_384 = _Cell(value_383)
                _stmt_stack[-1].append(value_384)
                value_385 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_384)
                _stmt_stack[-1].append(value_385)
                raise _Return(value_385)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_386)
                raise _Return(value_386)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290(state, local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3, local_t2p_l560_5d6fc149fa_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_4232b63ffcb1, unit_4d89f1d7a209, unit_51fda80c043a, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cd546fa290 = True
    with state._heap.frame(state, (local_t2p_l556_15b400df29_0, local_t2p_l557_e2803761bd_1, local_t2p_l558_a50ee4c0e6_2, local_t2p_l559_2c535902bc_3, local_t2p_l560_5d6fc149fa_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l559_2c535902bc_3.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l560_5d6fc149fa_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_7, value_9)
                value_11 = value_10
                value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_11,))
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_13)
                if value_14:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_15 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_15)
                                local_t2p_l561_b018810c9d_15 = value_15
                                _roots.scopes[-1].append(local_t2p_l561_b018810c9d_15)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_17 = local_t2p_l561_b018810c9d_15
                                value_18 = _Cell(value_17)
                                _stmt_stack[-1].append(value_18)
                                value_19 = _Cell("valid")
                                _stmt_stack[-1].append(value_19)
                                value_20 = True
                                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                                _stmt_stack[-1].append(value_21)
                                value_22 = _Cell(value_21)
                                _stmt_stack[-1].append(value_22)
                                value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_18, value_19, value_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_24 = local_t2p_l561_b018810c9d_15
                                value_25 = _Cell(value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell("data")
                                _stmt_stack[-1].append(value_26)
                                value_27 = local_t2p_l559_2c535902bc_3.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_25, value_26, value_28)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_30 = local_t2p_l561_b018810c9d_15
                            value_31 = value_30
                        raise _Return(value_31)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_32 = local_t2p_l559_2c535902bc_3.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _Cell("Date")
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(True)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_34, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_33, value_37)
                        value_39 = value_38
                        value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_39,))
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l562_5ff29ab6b7_40 = _roots.bind(_Cell(value_40))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        while True:
                            try:
                                value_42 = True
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_42:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_43 = local_t2p_l562_5ff29ab6b7_40.get()
                                    _stmt_stack[-1].append(value_43)
                                    value_44 = _Cell(value_43)
                                    _stmt_stack[-1].append(value_44)
                                    value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_44)
                                    if value_45:
                                        def value_46():
                                            with _roots.heap.statement_context:
                                                value_47 = local_t2p_l560_5d6fc149fa_4.get()
                                                _stmt_stack[-1].append(value_47)
                                                value_48 = _Cell(value_47)
                                                _stmt_stack[-1].append(value_48)
                                                value_49 = _Cell("Date")
                                                _stmt_stack[-1].append(value_49)
                                                value_50 = _Cell(True)
                                                _stmt_stack[-1].append(value_50)
                                                value_51 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_49, value_50)
                                                _stmt_stack[-1].append(value_51)
                                                value_52 = _Cell(value_51)
                                                _stmt_stack[-1].append(value_52)
                                                value_53 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsInstanceOf_100539____275a957317(state, value_48, value_52)
                                                value_54 = value_53
                                                value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_54,))
                                                _stmt_stack[-1].append(value_55)
                                                local_t2p_l562_5ff29ab6b7_40.value = value_55
                                        value_46()
                                    else:
                                        def value_56():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_56()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_57 = local_t2p_l562_5ff29ab6b7_40.get()
                                    _stmt_stack[-1].append(value_57)
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    value_59 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_58)
                                    if value_59:
                                        def value_60():
                                            with _roots.heap.statement_context:
                                                value_61 = local_t2p_l559_2c535902bc_3.get()
                                                _stmt_stack[-1].append(value_61)
                                                value_62 = _Cell(value_61)
                                                _stmt_stack[-1].append(value_62)
                                                value_63 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_62)
                                                value_64 = value_63
                                                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_64,))
                                                _stmt_stack[-1].append(value_65)
                                                value_66 = _Cell(value_65)
                                                _stmt_stack[-1].append(value_66)
                                                value_67 = local_t2p_l560_5d6fc149fa_4.get()
                                                _stmt_stack[-1].append(value_67)
                                                value_68 = _Cell(value_67)
                                                _stmt_stack[-1].append(value_68)
                                                value_69 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsToNumber_364436____2d28984535(state, value_68)
                                                value_70 = value_69
                                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_70,))
                                                _stmt_stack[-1].append(value_71)
                                                value_72 = _Cell(value_71)
                                                _stmt_stack[-1].append(value_72)
                                                value_73 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_66, value_72)
                                                value_74 = value_73
                                                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_74,))
                                                _stmt_stack[-1].append(value_75)
                                                local_t2p_l562_5ff29ab6b7_40.value = value_75
                                        value_60()
                                    else:
                                        def value_76():
                                            with _roots.heap.statement_context:
                                                raise _Break()
                                        value_76()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    raise _Break()
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                pass
                            except _Continue:
                                continue
                            except _Break:
                                break
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_77 = local_t2p_l562_5ff29ab6b7_40.get()
                    _stmt_stack[-1].append(value_77)
                    value_78 = value_77
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_79)
                if value_80:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_81 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                _stmt_stack[-1].append(value_81)
                                local_t2p_l563_4270d02cdb_81 = value_81
                                _roots.scopes[-1].append(local_t2p_l563_4270d02cdb_81)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_83 = local_t2p_l563_4270d02cdb_81
                                value_84 = _Cell(value_83)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell("valid")
                                _stmt_stack[-1].append(value_85)
                                value_86 = True
                                value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_86,))
                                _stmt_stack[-1].append(value_87)
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_84, value_85, value_88)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_90 = local_t2p_l563_4270d02cdb_81
                                value_91 = _Cell(value_90)
                                _stmt_stack[-1].append(value_91)
                                value_92 = _Cell("data")
                                _stmt_stack[-1].append(value_92)
                                value_93 = local_t2p_l559_2c535902bc_3.get()
                                _stmt_stack[-1].append(value_93)
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_91, value_92, value_94)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_96 = local_t2p_l563_4270d02cdb_81
                            value_97 = value_96
                        raise _Return(value_97)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_98 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_98)
                                value_99 = _Cell(value_98)
                                _stmt_stack[-1].append(value_99)
                                value_100 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_99)
                                _stmt_stack[-1].append(value_100)
                                local_t2p_l564_efa1141083_100 = value_100
                                _roots.scopes[-1].append(local_t2p_l564_efa1141083_100)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_102 = local_t2p_l564_efa1141083_100
                                value_103 = _Cell(value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = "isPlainObject"
                                value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                                _stmt_stack[-1].append(value_105)
                                value_106 = _Cell(value_105)
                                _stmt_stack[-1].append(value_106)
                                value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                                _stmt_stack[-1].append(value_107)
                                local_t2p_l565_579a05e406_107 = value_107
                                _roots.scopes[-1].append(local_t2p_l565_579a05e406_107)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_109 = local_t2p_l564_efa1141083_100
                                value_110 = _Cell(value_109)
                                _stmt_stack[-1].append(value_110)
                                value_111 = local_t2p_l565_579a05e406_107
                                value_112 = _Cell(value_111)
                                _stmt_stack[-1].append(value_112)
                                value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                                _stmt_stack[-1].append(value_113)
                                local_t2p_l566_9f1d9cc683_113 = value_113
                                _roots.scopes[-1].append(local_t2p_l566_9f1d9cc683_113)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_115 = local_t2p_l566_9f1d9cc683_113
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l564_efa1141083_100
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l565_579a05e406_107
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            with _roots.heap.scope_context:
                                try:
                                    value_121 = local_t2p_l559_2c535902bc_3.get()
                                    value_122 = _Cell(value_121)
                                    value_123 = _Vector([value_122], 1)
                                    local_t2p_l567_87123bd059_123 = _roots.bind(_Cell(value_123))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_125 = _roots.keep(local_t2p_l567_87123bd059_123)
                                value_126 = value_125
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = value_128
                        local_t2p_l568_4d938ee070_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l568_4d938ee070_129)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_131 = local_t2p_l568_4d938ee070_129
                    value_132 = _Cell(value_131)
                    _stmt_stack[-1].append(value_132)
                    value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_132)
                    if value_133:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_135 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_135)
                                value_136 = _Cell(value_135)
                                _stmt_stack[-1].append(value_136)
                                value_137 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_136)
                                _stmt_stack[-1].append(value_137)
                                local_t2p_l569_e4066fede4_137 = value_137
                                _roots.scopes[-1].append(local_t2p_l569_e4066fede4_137)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_139 = local_t2p_l569_e4066fede4_137
                                value_140 = _Cell(value_139)
                                _stmt_stack[-1].append(value_140)
                                value_141 = "isPlainObject"
                                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                _stmt_stack[-1].append(value_142)
                                value_143 = _Cell(value_142)
                                _stmt_stack[-1].append(value_143)
                                value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                                _stmt_stack[-1].append(value_144)
                                local_t2p_l570_031a6232cd_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l570_031a6232cd_144)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_146 = local_t2p_l569_e4066fede4_137
                                value_147 = _Cell(value_146)
                                _stmt_stack[-1].append(value_147)
                                value_148 = local_t2p_l570_031a6232cd_144
                                value_149 = _Cell(value_148)
                                _stmt_stack[-1].append(value_149)
                                value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                                _stmt_stack[-1].append(value_150)
                                local_t2p_l571_1d9b267f7c_150 = value_150
                                _roots.scopes[-1].append(local_t2p_l571_1d9b267f7c_150)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_152 = local_t2p_l571_1d9b267f7c_150
                            value_153 = _Cell(value_152)
                            _stmt_stack[-1].append(value_153)
                            value_154 = local_t2p_l569_e4066fede4_137
                            value_155 = _Cell(value_154)
                            _stmt_stack[-1].append(value_155)
                            value_156 = local_t2p_l570_031a6232cd_144
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            with _roots.heap.scope_context:
                                try:
                                    value_158 = local_t2p_l560_5d6fc149fa_4.get()
                                    value_159 = _Cell(value_158)
                                    value_160 = _Vector([value_159], 1)
                                    local_t2p_l572_9c6a68fa26_160 = _roots.bind(_Cell(value_160))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_162 = _roots.keep(local_t2p_l572_9c6a68fa26_160)
                                value_163 = value_162
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = value_165
                        value_134 = value_166
                    else:
                        value_167 = local_t2p_l568_4d938ee070_129
                        value_134 = value_167
                    value_168 = _roots.keep(value_134)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_169)
                if value_170:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_171 = _Cell("bKeys")
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(False)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_171, value_172)
                            _stmt_stack[-1].append(value_173)
                            local_t2p_l573_faea95a5e7_173 = value_173
                            _roots.scopes[-1].append(local_t2p_l573_faea95a5e7_173)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_175 = _Cell("sharedKeys")
                            _stmt_stack[-1].append(value_175)
                            value_176 = _Cell(False)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_175, value_176)
                            _stmt_stack[-1].append(value_177)
                            local_t2p_l574_0796ad2be3_177 = value_177
                            _roots.scopes[-1].append(local_t2p_l574_0796ad2be3_177)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_179 = _Cell("newObj")
                            _stmt_stack[-1].append(value_179)
                            value_180 = _Cell(False)
                            _stmt_stack[-1].append(value_180)
                            value_181 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_179, value_180)
                            _stmt_stack[-1].append(value_181)
                            local_t2p_l575_47f4bb310b_181 = _roots.bind(_Cell(value_181))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_183 = local_t2p_l573_faea95a5e7_173
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_185 = _Cell("Object")
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = _Cell(True)
                                    _stmt_stack[-1].append(value_186)
                                    value_187 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_185, value_186)
                                    _stmt_stack[-1].append(value_187)
                                    local_t2p_l576_40d0b7954d_187 = value_187
                                    _roots.scopes[-1].append(local_t2p_l576_40d0b7954d_187)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_189 = local_t2p_l576_40d0b7954d_187
                                    value_190 = _Cell(value_189)
                                    _stmt_stack[-1].append(value_190)
                                    value_191 = "keys"
                                    value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                    _stmt_stack[-1].append(value_192)
                                    value_193 = _Cell(value_192)
                                    _stmt_stack[-1].append(value_193)
                                    value_194 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_190, value_193)
                                    _stmt_stack[-1].append(value_194)
                                    local_t2p_l577_ad277bd12b_194 = value_194
                                    _roots.scopes[-1].append(local_t2p_l577_ad277bd12b_194)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_196 = local_t2p_l576_40d0b7954d_187
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = local_t2p_l577_ad277bd12b_194
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_197, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    local_t2p_l578_3cf192e1e4_200 = value_200
                                    _roots.scopes[-1].append(local_t2p_l578_3cf192e1e4_200)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_202 = local_t2p_l578_3cf192e1e4_200
                                value_203 = _Cell(value_202)
                                _stmt_stack[-1].append(value_203)
                                value_204 = local_t2p_l576_40d0b7954d_187
                                value_205 = _Cell(value_204)
                                _stmt_stack[-1].append(value_205)
                                value_206 = local_t2p_l577_ad277bd12b_194
                                value_207 = _Cell(value_206)
                                _stmt_stack[-1].append(value_207)
                                with _roots.heap.scope_context:
                                    try:
                                        value_208 = local_t2p_l560_5d6fc149fa_4.get()
                                        value_209 = _Cell(value_208)
                                        value_210 = _Vector([value_209], 1)
                                        local_t2p_l579_5663c96628_210 = _roots.bind(_Cell(value_210))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_212 = _roots.keep(local_t2p_l579_5663c96628_210)
                                    value_213 = value_212
                                value_214 = _Cell(value_213)
                                _stmt_stack[-1].append(value_214)
                                value_215 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_203, value_205, value_207, value_214)
                                _stmt_stack[-1].append(value_215)
                                value_216 = value_215
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_184, value_217)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_219 = local_t2p_l574_0796ad2be3_177
                            value_220 = _Cell(value_219)
                            _stmt_stack[-1].append(value_220)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_221 = _Cell("Object")
                                            _stmt_stack[-1].append(value_221)
                                            value_222 = _Cell(True)
                                            _stmt_stack[-1].append(value_222)
                                            value_223 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_221, value_222)
                                            _stmt_stack[-1].append(value_223)
                                            local_t2p_l580_2e3b90f1e5_223 = value_223
                                            _roots.scopes[-1].append(local_t2p_l580_2e3b90f1e5_223)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_225 = local_t2p_l580_2e3b90f1e5_223
                                            value_226 = _Cell(value_225)
                                            _stmt_stack[-1].append(value_226)
                                            value_227 = "keys"
                                            value_228 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_227,))
                                            _stmt_stack[-1].append(value_228)
                                            value_229 = _Cell(value_228)
                                            _stmt_stack[-1].append(value_229)
                                            value_230 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_226, value_229)
                                            _stmt_stack[-1].append(value_230)
                                            local_t2p_l581_a21ccbd132_230 = value_230
                                            _roots.scopes[-1].append(local_t2p_l581_a21ccbd132_230)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_232 = local_t2p_l580_2e3b90f1e5_223
                                            value_233 = _Cell(value_232)
                                            _stmt_stack[-1].append(value_233)
                                            value_234 = local_t2p_l581_a21ccbd132_230
                                            value_235 = _Cell(value_234)
                                            _stmt_stack[-1].append(value_235)
                                            value_236 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_233, value_235)
                                            _stmt_stack[-1].append(value_236)
                                            local_t2p_l582_9d7e92cd4c_236 = value_236
                                            _roots.scopes[-1].append(local_t2p_l582_9d7e92cd4c_236)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_238 = local_t2p_l582_9d7e92cd4c_236
                                        value_239 = _Cell(value_238)
                                        _stmt_stack[-1].append(value_239)
                                        value_240 = local_t2p_l580_2e3b90f1e5_223
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = local_t2p_l581_a21ccbd132_230
                                        value_243 = _Cell(value_242)
                                        _stmt_stack[-1].append(value_243)
                                        def value_244():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_245 = local_t2p_l559_2c535902bc_3.get()
                                                    value_246 = _Cell(value_245)
                                                    value_247 = _Vector([value_246], 1)
                                                    local_t2p_l583_86a49d153c_247 = _roots.bind(_Cell(value_247))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_249 = _roots.keep(local_t2p_l583_86a49d153c_247)
                                                value_250 = value_249
                                            return value_250
                                        value_251 = _roots.keep(value_244())
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_239, value_241, value_243, value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = value_253
                                    local_t2p_l584_57f02854f9_254 = value_254
                                    _roots.scopes[-1].append(local_t2p_l584_57f02854f9_254)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_256 = local_t2p_l584_57f02854f9_254
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = "filter"
                                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                                    _stmt_stack[-1].append(value_261)
                                    local_t2p_l585_ac66cdd81c_261 = value_261
                                    _roots.scopes[-1].append(local_t2p_l585_ac66cdd81c_261)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_263 = local_t2p_l584_57f02854f9_254
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = local_t2p_l585_ac66cdd81c_261
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                                    _stmt_stack[-1].append(value_267)
                                    local_t2p_l586_d888c7611e_267 = value_267
                                    _roots.scopes[-1].append(local_t2p_l586_d888c7611e_267)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_269 = local_t2p_l586_d888c7611e_267
                                value_270 = _Cell(value_269)
                                _stmt_stack[-1].append(value_270)
                                value_271 = local_t2p_l584_57f02854f9_254
                                value_272 = _Cell(value_271)
                                _stmt_stack[-1].append(value_272)
                                value_273 = local_t2p_l585_ac66cdd81c_261
                                value_274 = _Cell(value_273)
                                _stmt_stack[-1].append(value_274)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_275 = _Cell("")
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = _Cell("(key) => bKeys.indexOf(key) !== -1")
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(False)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = _Cell(True)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = local_t2p_l573_faea95a5e7_173
                                        value_281 = _Cell(value_280)
                                        _stmt_stack[-1].append(value_281)
                                        def value_282(capture0):
                                            def invoke(argument1, argument2, argument3, argument4):
                                                return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                            def clone():
                                                value_283 = capture0.get()
                                                value_284 = _Cell(value_283)
                                                return value_282(value_284)
                                            return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_4cfa8e02a6), (state, capture0,))
                                        value_285 = _roots.keep(value_282(value_281))
                                        value_286 = _Cell(value_285)
                                        _stmt_stack[-1].append(value_286)
                                        value_287 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_275, value_276, value_277, value_278, value_279, value_286)
                                        _stmt_stack[-1].append(value_287)
                                        value_288 = _Cell(value_287)
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = _roots.keep(_Vector([value_288], 1))
                                        local_t2p_l587_ef53ba7415_289 = _roots.bind(_Cell(value_289))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_291 = _roots.keep(local_t2p_l587_ef53ba7415_289)
                                    value_292 = value_291
                                value_293 = _Cell(value_292)
                                _stmt_stack[-1].append(value_293)
                                value_294 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_293)
                                _stmt_stack[-1].append(value_294)
                                value_295 = value_294
                            value_296 = _Cell(value_295)
                            _stmt_stack[-1].append(value_296)
                            value_297 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_220, value_296)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_298 = local_t2p_l575_47f4bb310b_181.get()
                            _stmt_stack[-1].append(value_298)
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_300 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_300)
                                    local_t2p_l588_bc059e6636_300 = value_300
                                    _roots.scopes[-1].append(local_t2p_l588_bc059e6636_300)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_302 = local_t2p_l588_bc059e6636_300
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = local_t2p_l559_2c535902bc_3.get()
                                    _stmt_stack[-1].append(value_304)
                                    value_305 = _Cell(value_304)
                                    _stmt_stack[-1].append(value_305)
                                    value_306 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_303, value_305)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_307 = local_t2p_l588_bc059e6636_300
                                    value_308 = _Cell(value_307)
                                    _stmt_stack[-1].append(value_308)
                                    value_309 = local_t2p_l560_5d6fc149fa_4.get()
                                    _stmt_stack[-1].append(value_309)
                                    value_310 = _Cell(value_309)
                                    _stmt_stack[-1].append(value_310)
                                    value_311 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsCopyDataProperties_3927_6916c1250d(state, value_308, value_310)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_312 = local_t2p_l588_bc059e6636_300
                                value_313 = value_312
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_299, value_314)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_316 = _Cell("Object")
                                    _stmt_stack[-1].append(value_316)
                                    value_317 = _Cell(True)
                                    _stmt_stack[-1].append(value_317)
                                    value_318 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_316, value_317)
                                    _stmt_stack[-1].append(value_318)
                                    value_319 = _Cell(value_318)
                                    _stmt_stack[-1].append(value_319)
                                    value_320 = _Cell("prototype")
                                    _stmt_stack[-1].append(value_320)
                                    value_321 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_319, value_320)
                                    _stmt_stack[-1].append(value_321)
                                    value_322 = _Cell(value_321)
                                    _stmt_stack[-1].append(value_322)
                                    value_323 = _Cell("hasOwnProperty")
                                    _stmt_stack[-1].append(value_323)
                                    value_324 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_322, value_323)
                                    _stmt_stack[-1].append(value_324)
                                    local_t2p_l589_4a5b73129b_324 = value_324
                                    _roots.scopes[-1].append(local_t2p_l589_4a5b73129b_324)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_326 = local_t2p_l589_4a5b73129b_324
                                    value_327 = _Cell(value_326)
                                    _stmt_stack[-1].append(value_327)
                                    value_328 = "call"
                                    value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                                    _stmt_stack[-1].append(value_329)
                                    value_330 = _Cell(value_329)
                                    _stmt_stack[-1].append(value_330)
                                    value_331 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_327, value_330)
                                    _stmt_stack[-1].append(value_331)
                                    local_t2p_l590_c8a82b8591_331 = value_331
                                    _roots.scopes[-1].append(local_t2p_l590_c8a82b8591_331)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_333 = local_t2p_l589_4a5b73129b_324
                                    value_334 = _Cell(value_333)
                                    _stmt_stack[-1].append(value_334)
                                    value_335 = local_t2p_l590_c8a82b8591_331
                                    value_336 = _Cell(value_335)
                                    _stmt_stack[-1].append(value_336)
                                    value_337 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_334, value_336)
                                    _stmt_stack[-1].append(value_337)
                                    local_t2p_l591_f4ccb114d8_337 = value_337
                                    _roots.scopes[-1].append(local_t2p_l591_f4ccb114d8_337)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_339 = local_t2p_l591_f4ccb114d8_337
                                value_340 = _Cell(value_339)
                                _stmt_stack[-1].append(value_340)
                                value_341 = local_t2p_l589_4a5b73129b_324
                                value_342 = _Cell(value_341)
                                _stmt_stack[-1].append(value_342)
                                value_343 = local_t2p_l590_c8a82b8591_331
                                value_344 = _Cell(value_343)
                                _stmt_stack[-1].append(value_344)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_345 = local_t2p_l575_47f4bb310b_181.get()
                                        _stmt_stack[-1].append(value_345)
                                        value_346 = _Cell(value_345)
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_346)
                                        _stmt_stack[-1].append(value_347)
                                        value_348 = _Cell(value_347)
                                        _stmt_stack[-1].append(value_348)
                                        value_349 = "__proto__"
                                        value_350 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_349,))
                                        _stmt_stack[-1].append(value_350)
                                        value_351 = _Cell(value_350)
                                        _stmt_stack[-1].append(value_351)
                                        value_352 = _roots.keep(_Vector([value_348, value_351], 2))
                                        local_t2p_l592_8741627745_352 = _roots.bind(_Cell(value_352))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_354 = _roots.keep(local_t2p_l592_8741627745_352)
                                    value_355 = value_354
                                value_356 = _Cell(value_355)
                                _stmt_stack[-1].append(value_356)
                                value_357 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_340, value_342, value_344, value_356)
                                _stmt_stack[-1].append(value_357)
                                value_358 = value_357
                            value_359 = _Cell(value_358)
                            _stmt_stack[-1].append(value_359)
                            value_360 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_359)
                            if value_360:
                                _stmt_stack.append([])
                                try:
                                    value_361 = local_t2p_l575_47f4bb310b_181.get()
                                    _stmt_stack[-1].append(value_361)
                                    value_362 = _Cell(value_361)
                                    _stmt_stack[-1].append(value_362)
                                    value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                                    _stmt_stack[-1].append(value_363)
                                    value_364 = _Cell(value_363)
                                    _stmt_stack[-1].append(value_364)
                                    value_365 = "__proto__"
                                    value_366 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_365,))
                                    _stmt_stack[-1].append(value_366)
                                    value_367 = _Cell(value_366)
                                    _stmt_stack[-1].append(value_367)
                                    value_368 = _Cell(True)
                                    _stmt_stack[-1].append(value_368)
                                    value_369 = unit_73e301235121.fn_t2p_rt_core_ts_jsDeleteKeyMode_351297____f2c2de7101(state, value_364, value_367, value_368)
                                    value_370 = value_369
                                    value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_370,))
                                    _stmt_stack[-1].append(value_371)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                            else:
                                pass
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_372 = local_t2p_l574_0796ad2be3_177
                                    value_373 = _Cell(value_372)
                                    _stmt_stack[-1].append(value_373)
                                    value_374 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_373)
                                    _stmt_stack[-1].append(value_374)
                                    value_375 = _Cell(value_374)
                                    _stmt_stack[-1].append(value_375)
                                    value_376 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_375)
                                    _stmt_stack[-1].append(value_376)
                                    local_t2p_l593_49880a0aff_376 = _roots.bind(_Cell(value_376))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_378 = local_t2p_l593_49880a0aff_376.get()
                                    _stmt_stack[-1].append(value_378)
                                    value_379 = _Cell(value_378)
                                    _stmt_stack[-1].append(value_379)
                                    value_380 = _Cell(0.0)
                                    _stmt_stack[-1].append(value_380)
                                    value_381 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_379, value_380)
                                    local_t2p_l594_2eb9e74e20_381 = value_381
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    value_383 = None
                                    try:
                                        try:
                                            def value_385():
                                                nonlocal local_t2p_l594_2eb9e74e20_381
                                                with _roots.heap.statement_context:
                                                    while True:
                                                        try:
                                                            value_386 = local_t2p_l594_2eb9e74e20_381
                                                            value_387 = value_386 >= 0.0
                                                            value_388 = value_387
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        if not value_388:
                                                            break
                                                        try:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_389 = local_t2p_l593_49880a0aff_376.get()
                                                                    _stmt_stack[-1].append(value_389)
                                                                    value_390 = _Cell(value_389)
                                                                    _stmt_stack[-1].append(value_390)
                                                                    value_391 = local_t2p_l594_2eb9e74e20_381
                                                                    value_392 = _Cell(value_391)
                                                                    _stmt_stack[-1].append(value_392)
                                                                    value_393 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_390, value_392)
                                                                    _stmt_stack[-1].append(value_393)
                                                                    value_394 = _Cell(value_393)
                                                                    _stmt_stack[-1].append(value_394)
                                                                    value_395 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsToStringChecked_133429__48b354e19b(state, value_394)
                                                                    local_t2p_l595_702cd2a90c_395 = value_395
                                                                with _roots.heap.statement_context:
                                                                    value_397 = _Cell("sharedValue")
                                                                    _stmt_stack[-1].append(value_397)
                                                                    value_398 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_398)
                                                                    value_399 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_397, value_398)
                                                                    _stmt_stack[-1].append(value_399)
                                                                    local_t2p_l596_a29b823e1a_399 = value_399
                                                                    _roots.scopes[-1].append(local_t2p_l596_a29b823e1a_399)
                                                                with _roots.heap.statement_context:
                                                                    value_401 = local_t2p_l595_702cd2a90c_395
                                                                    value_402 = value_401
                                                                    value_403 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_402,))
                                                                    _stmt_stack[-1].append(value_403)
                                                                    value_404 = _Cell(value_403)
                                                                    _stmt_stack[-1].append(value_404)
                                                                    value_405 = "__proto__"
                                                                    value_406 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_405,))
                                                                    _stmt_stack[-1].append(value_406)
                                                                    value_407 = _Cell(value_406)
                                                                    _stmt_stack[-1].append(value_407)
                                                                    value_408 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_404, value_407)
                                                                    value_409 = value_408
                                                                    value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_409,))
                                                                    _stmt_stack[-1].append(value_410)
                                                                    value_411 = _Cell(value_410)
                                                                    _stmt_stack[-1].append(value_411)
                                                                    value_412 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_411)
                                                                    if value_412:
                                                                        with _roots.heap.statement_context:
                                                                            raise _Continue()
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    value_413 = local_t2p_l596_a29b823e1a_399
                                                                    value_414 = _Cell(value_413)
                                                                    _stmt_stack[-1].append(value_414)
                                                                    value_415 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:57106")
                                                                    _stmt_stack[-1].append(value_415)
                                                                    value_416 = _Cell("mergeValues")
                                                                    _stmt_stack[-1].append(value_416)
                                                                    value_417 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_417)
                                                                    value_418 = _Cell("function mergeValues(a, b) {\n    // const aType = parse.t(a);\n    // const bType = parse.t(b);\n    if (a === b) {\n        return { valid: true, data: a };\n    }\n    if (a instanceof Date && b instanceof Date && +a === +b) {\n        return { valid: true, data: a };\n    }\n    if (util.isPlainObject(a) && util.isPlainObject(b)) {\n        const bKeys = Object.keys(b);\n        const sharedKeys = Object.keys(a).filter((key) => bKeys.indexOf(key) !== -1);\n        const newObj = { ...a, ...b };\n        if (Object.prototype.hasOwnProperty.call(newObj, \"__proto__\"))\n            delete newObj.__proto__;\n        for (const key of sharedKeys) {\n            if (key === \"__proto__\")\n                continue;\n            const sharedValue = mergeValues(a[key], b[key]);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [key, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newObj[key] = sharedValue.data;\n        }\n        return { valid: true, data: newObj };\n    }\n    if (Array.isArray(a) && Array.isArray(b)) {\n        if (a.length !== b.length) {\n            return { valid: false, mergeErrorPath: [] };\n        }\n        const newArray = [];\n        for (let index = 0; index < a.length; index++) {\n            const itemA = a[index];\n            const itemB = b[index];\n            const sharedValue = mergeValues(itemA, itemB);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [index, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newArray.push(sharedValue.data);\n        }\n        return { valid: true, data: newArray };\n    }\n    return { valid: false, mergeErrorPath: [] };\n}")
                                                                    _stmt_stack[-1].append(value_418)
                                                                    value_419 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_419)
                                                                    value_420 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_420)
                                                                    def value_421():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_421()
                                                                        return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b), (state, ))
                                                                    value_422 = _roots.keep(value_421())
                                                                    value_423 = _Cell(value_422)
                                                                    _stmt_stack[-1].append(value_423)
                                                                    value_424 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_415, value_416, value_417, value_418, value_419, value_420, value_423)
                                                                    _stmt_stack[-1].append(value_424)
                                                                    value_425 = _Cell(value_424)
                                                                    _stmt_stack[-1].append(value_425)
                                                                    value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_426)
                                                                    value_427 = _Cell(value_426)
                                                                    _stmt_stack[-1].append(value_427)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_428 = local_t2p_l559_2c535902bc_3.get()
                                                                            _stmt_stack[-1].append(value_428)
                                                                            value_429 = _Cell(value_428)
                                                                            _stmt_stack[-1].append(value_429)
                                                                            value_430 = local_t2p_l595_702cd2a90c_395
                                                                            value_431 = value_430
                                                                            value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                                                            _stmt_stack[-1].append(value_432)
                                                                            value_433 = _Cell(value_432)
                                                                            _stmt_stack[-1].append(value_433)
                                                                            value_434 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_429, value_433)
                                                                            _stmt_stack[-1].append(value_434)
                                                                            value_435 = _Cell(value_434)
                                                                            _stmt_stack[-1].append(value_435)
                                                                            value_436 = local_t2p_l560_5d6fc149fa_4.get()
                                                                            _stmt_stack[-1].append(value_436)
                                                                            value_437 = _Cell(value_436)
                                                                            _stmt_stack[-1].append(value_437)
                                                                            value_438 = local_t2p_l595_702cd2a90c_395
                                                                            value_439 = value_438
                                                                            value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                                                                            _stmt_stack[-1].append(value_440)
                                                                            value_441 = _Cell(value_440)
                                                                            _stmt_stack[-1].append(value_441)
                                                                            value_442 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_437, value_441)
                                                                            _stmt_stack[-1].append(value_442)
                                                                            value_443 = _Cell(value_442)
                                                                            _stmt_stack[-1].append(value_443)
                                                                            value_444 = _roots.keep(_Vector([value_435, value_443], 2))
                                                                            local_t2p_l597_1c17ea01e4_444 = _roots.bind(_Cell(value_444))
                                                                        value_446 = _roots.keep(local_t2p_l597_1c17ea01e4_444)
                                                                        value_447 = value_446
                                                                    value_448 = _Cell(value_447)
                                                                    _stmt_stack[-1].append(value_448)
                                                                    value_449 = _Cell("mergeValues")
                                                                    _stmt_stack[-1].append(value_449)
                                                                    value_450 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_450)
                                                                    value_451 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_425, value_427, value_448, value_449, value_450)
                                                                    _stmt_stack[-1].append(value_451)
                                                                    value_452 = _Cell(value_451)
                                                                    _stmt_stack[-1].append(value_452)
                                                                    value_453 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_414, value_452)
                                                                with _roots.heap.statement_context:
                                                                    value_454 = local_t2p_l596_a29b823e1a_399
                                                                    value_455 = _Cell(value_454)
                                                                    _stmt_stack[-1].append(value_455)
                                                                    value_456 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_455)
                                                                    _stmt_stack[-1].append(value_456)
                                                                    value_457 = _Cell(value_456)
                                                                    _stmt_stack[-1].append(value_457)
                                                                    value_458 = _Cell("valid")
                                                                    _stmt_stack[-1].append(value_458)
                                                                    value_459 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_457, value_458)
                                                                    _stmt_stack[-1].append(value_459)
                                                                    value_460 = _Cell(value_459)
                                                                    _stmt_stack[-1].append(value_460)
                                                                    value_461 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_460)
                                                                    value_462 = not (value_461)
                                                                    value_463 = value_462
                                                                    value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_463,))
                                                                    _stmt_stack[-1].append(value_464)
                                                                    value_465 = _Cell(value_464)
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_465)
                                                                    if value_466:
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_467 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                                    _stmt_stack[-1].append(value_467)
                                                                                    local_t2p_l598_9c43c683aa_467 = value_467
                                                                                    _roots.scopes[-1].append(local_t2p_l598_9c43c683aa_467)
                                                                                with _roots.heap.statement_context:
                                                                                    value_469 = local_t2p_l598_9c43c683aa_467
                                                                                    value_470 = _Cell(value_469)
                                                                                    _stmt_stack[-1].append(value_470)
                                                                                    value_471 = _Cell("valid")
                                                                                    _stmt_stack[-1].append(value_471)
                                                                                    value_472 = False
                                                                                    value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_472,))
                                                                                    _stmt_stack[-1].append(value_473)
                                                                                    value_474 = _Cell(value_473)
                                                                                    _stmt_stack[-1].append(value_474)
                                                                                    value_475 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_470, value_471, value_474)
                                                                                with _roots.heap.statement_context:
                                                                                    value_476 = local_t2p_l598_9c43c683aa_467
                                                                                    value_477 = _Cell(value_476)
                                                                                    _stmt_stack[-1].append(value_477)
                                                                                    value_478 = _Cell("mergeErrorPath")
                                                                                    _stmt_stack[-1].append(value_478)
                                                                                    with _roots.heap.scope_context:
                                                                                        try:
                                                                                            value_479 = _Vector([], 0)
                                                                                            local_t2p_l599_5709d435a3_479 = _roots.bind(_Cell(value_479))
                                                                                        finally:
                                                                                            if _stmt_heap.tables:
                                                                                                _stmt_heap.work += 1
                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                    _stmt_heap.collect()
                                                                                        with _roots.heap.statement_context:
                                                                                            value_481 = local_t2p_l599_5709d435a3_479.get()
                                                                                            _stmt_stack[-1].append(value_481)
                                                                                            value_482 = local_t2p_l595_702cd2a90c_395
                                                                                            value_483 = value_482
                                                                                            value_484 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_483,))
                                                                                            _stmt_stack[-1].append(value_484)
                                                                                            value_485 = value_481.capacity
                                                                                            try:
                                                                                                value_481.cells.append(_Cell(value_484))
                                                                                                value_486 = len(value_481.cells)
                                                                                                value_481.capacity = value_485 if value_486 <= value_485 else max(value_486, max(1, value_485 * 2))
                                                                                                if value_481.capacity != value_485:
                                                                                                    value_481.owner = object()
                                                                                            except (MemoryError, OverflowError):
                                                                                                raise PortableFault(1, None)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_487 = _roots.keep(local_t2p_l599_5709d435a3_479)
                                                                                            value_488 = _Cell(value_487)
                                                                                            _stmt_stack[-1].append(value_488)
                                                                                            value_489 = local_t2p_l596_a29b823e1a_399
                                                                                            value_490 = _Cell(value_489)
                                                                                            _stmt_stack[-1].append(value_490)
                                                                                            value_491 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_490)
                                                                                            _stmt_stack[-1].append(value_491)
                                                                                            value_492 = _Cell(value_491)
                                                                                            _stmt_stack[-1].append(value_492)
                                                                                            value_493 = _Cell("mergeErrorPath")
                                                                                            _stmt_stack[-1].append(value_493)
                                                                                            value_494 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_492, value_493)
                                                                                            _stmt_stack[-1].append(value_494)
                                                                                            value_495 = _Cell(value_494)
                                                                                            _stmt_stack[-1].append(value_495)
                                                                                            value_496 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_488, value_495)
                                                                                        value_497 = _roots.keep(local_t2p_l599_5709d435a3_479)
                                                                                        value_498 = value_497
                                                                                    value_499 = _Cell(value_498)
                                                                                    _stmt_stack[-1].append(value_499)
                                                                                    value_500 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_499)
                                                                                    _stmt_stack[-1].append(value_500)
                                                                                    value_501 = _Cell(value_500)
                                                                                    _stmt_stack[-1].append(value_501)
                                                                                    value_502 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_477, value_478, value_501)
                                                                                value_503 = local_t2p_l598_9c43c683aa_467
                                                                                value_504 = value_503
                                                                            raise _Return(value_504)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_505 = local_t2p_l575_47f4bb310b_181.get()
                                                                            _stmt_stack[-1].append(value_505)
                                                                            value_506 = _Cell(value_505)
                                                                            _stmt_stack[-1].append(value_506)
                                                                            value_507 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_506)
                                                                            _stmt_stack[-1].append(value_507)
                                                                            local_t2p_l600_fe6a3b0fe8_507 = value_507
                                                                            _roots.scopes[-1].append(local_t2p_l600_fe6a3b0fe8_507)
                                                                        try:
                                                                            value_509 = local_t2p_l595_702cd2a90c_395
                                                                            value_510 = value_509
                                                                            value_511 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_510,))
                                                                            local_t2p_l601_17bd24895f_511 = value_511
                                                                            _roots.scopes[-1].append(local_t2p_l601_17bd24895f_511)
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_513 = local_t2p_l596_a29b823e1a_399
                                                                                value_514 = _Cell(value_513)
                                                                                _stmt_stack[-1].append(value_514)
                                                                                value_515 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_514)
                                                                                _stmt_stack[-1].append(value_515)
                                                                                value_516 = _Cell(value_515)
                                                                                _stmt_stack[-1].append(value_516)
                                                                                value_517 = _Cell("data")
                                                                                _stmt_stack[-1].append(value_517)
                                                                                value_518 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_516, value_517)
                                                                                _stmt_stack[-1].append(value_518)
                                                                                local_t2p_l602_35ad8f350d_518 = value_518
                                                                                _roots.scopes[-1].append(local_t2p_l602_35ad8f350d_518)
                                                                            with _roots.heap.statement_context:
                                                                                value_520 = local_t2p_l600_fe6a3b0fe8_507
                                                                                value_521 = _Cell(value_520)
                                                                                _stmt_stack[-1].append(value_521)
                                                                                value_522 = local_t2p_l601_17bd24895f_511
                                                                                value_523 = _Cell(value_522)
                                                                                _stmt_stack[-1].append(value_523)
                                                                                value_524 = local_t2p_l602_35ad8f350d_518
                                                                                value_525 = _Cell(value_524)
                                                                                _stmt_stack[-1].append(value_525)
                                                                                value_526 = _Cell(True)
                                                                                _stmt_stack[-1].append(value_526)
                                                                                value_527 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_521, value_523, value_525, value_526)
                                                                            value_528 = local_t2p_l602_35ad8f350d_518
                                                                            value_529 = value_528
                                                                        value_530 = _roots.keep(value_529)
                                                        except _Continue:
                                                            pass
                                                        except _Break:
                                                            break
                                                        try:
                                                            with _roots.heap.statement_context:
                                                                value_531 = local_t2p_l593_49880a0aff_376.get()
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = _Cell(value_531)
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = local_t2p_l594_2eb9e74e20_381
                                                                value_534 = value_533 + 1.0
                                                                value_535 = _Cell(value_534)
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_532, value_535)
                                                                local_t2p_l594_2eb9e74e20_381 = value_536
                                                        except _Continue:
                                                            continue
                                                        except _Break:
                                                            break
                                            value_385()
                                        except _Thrown as value_384:
                                            if value_384.type_key == "_exception_e18b50ad06c684":
                                                with _roots.heap.scope_context:
                                                    local_t2p_l603_659002e41b_536 = _roots.bind(_Cell(value_384.value))
                                                    with _roots.heap.statement_context:
                                                        value_538 = None
                                                        try:
                                                            try:
                                                                def value_540():
                                                                    nonlocal local_t2p_l594_2eb9e74e20_381
                                                                    with _roots.heap.statement_context:
                                                                        value_541 = local_t2p_l593_49880a0aff_376.get()
                                                                        _stmt_stack[-1].append(value_541)
                                                                        value_542 = _Cell(value_541)
                                                                        _stmt_stack[-1].append(value_542)
                                                                        value_543 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_542)
                                                                value_540()
                                                            except _Thrown as value_539:
                                                                if value_539.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l604_5c73495b6a_543 = _roots.bind(_Cell(value_539.value))
                                                                else:
                                                                    raise
                                                        except BaseException as value_539:
                                                            value_538 = value_539
                                                        if not isinstance(value_538, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_538):
                                                                    pass
                                                            except BaseException as value_539:
                                                                value_538 = value_539
                                                        if value_538 is not None:
                                                            raise value_538
                                                    with _roots.heap.statement_context:
                                                        value_545 = local_t2p_l603_659002e41b_536.get()
                                                        _stmt_stack[-1].append(value_545)
                                                        raise _Thrown("_exception_e18b50ad06c684", value_545, True)
                                            else:
                                                raise
                                    except BaseException as value_384:
                                        value_383 = value_384
                                    if not isinstance(value_383, (_Exit, _Abort)):
                                        try:
                                            with _Unwinding(state, value_383):
                                                def value_546():
                                                    nonlocal local_t2p_l594_2eb9e74e20_381
                                                    with _roots.heap.statement_context:
                                                        value_547 = local_t2p_l593_49880a0aff_376.get()
                                                        _stmt_stack[-1].append(value_547)
                                                        value_548 = _Cell(value_547)
                                                        _stmt_stack[-1].append(value_548)
                                                        value_549 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_548)
                                                value_546()
                                        except BaseException as value_384:
                                            value_383 = value_384
                                    if value_383 is not None:
                                        raise value_383
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_550 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_550)
                                    local_t2p_l605_f3210bc4db_550 = value_550
                                    _roots.scopes[-1].append(local_t2p_l605_f3210bc4db_550)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_552 = local_t2p_l605_f3210bc4db_550
                                    value_553 = _Cell(value_552)
                                    _stmt_stack[-1].append(value_553)
                                    value_554 = _Cell("valid")
                                    _stmt_stack[-1].append(value_554)
                                    value_555 = True
                                    value_556 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_555,))
                                    _stmt_stack[-1].append(value_556)
                                    value_557 = _Cell(value_556)
                                    _stmt_stack[-1].append(value_557)
                                    value_558 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_553, value_554, value_557)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_559 = local_t2p_l605_f3210bc4db_550
                                    value_560 = _Cell(value_559)
                                    _stmt_stack[-1].append(value_560)
                                    value_561 = _Cell("data")
                                    _stmt_stack[-1].append(value_561)
                                    value_562 = local_t2p_l575_47f4bb310b_181.get()
                                    _stmt_stack[-1].append(value_562)
                                    value_563 = _Cell(value_562)
                                    _stmt_stack[-1].append(value_563)
                                    value_564 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_563)
                                    _stmt_stack[-1].append(value_564)
                                    value_565 = _Cell(value_564)
                                    _stmt_stack[-1].append(value_565)
                                    value_566 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_560, value_561, value_565)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_567 = local_t2p_l605_f3210bc4db_550
                                value_568 = value_567
                            raise _Return(value_568)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_569 = _Cell("Array")
                                _stmt_stack[-1].append(value_569)
                                value_570 = _Cell(True)
                                _stmt_stack[-1].append(value_570)
                                value_571 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_569, value_570)
                                _stmt_stack[-1].append(value_571)
                                local_t2p_l606_548bfca67e_571 = value_571
                                _roots.scopes[-1].append(local_t2p_l606_548bfca67e_571)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_573 = local_t2p_l606_548bfca67e_571
                                value_574 = _Cell(value_573)
                                _stmt_stack[-1].append(value_574)
                                value_575 = "isArray"
                                value_576 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_575,))
                                _stmt_stack[-1].append(value_576)
                                value_577 = _Cell(value_576)
                                _stmt_stack[-1].append(value_577)
                                value_578 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_574, value_577)
                                _stmt_stack[-1].append(value_578)
                                local_t2p_l607_d1388aeabe_578 = value_578
                                _roots.scopes[-1].append(local_t2p_l607_d1388aeabe_578)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_580 = local_t2p_l606_548bfca67e_571
                                value_581 = _Cell(value_580)
                                _stmt_stack[-1].append(value_581)
                                value_582 = local_t2p_l607_d1388aeabe_578
                                value_583 = _Cell(value_582)
                                _stmt_stack[-1].append(value_583)
                                value_584 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_581, value_583)
                                _stmt_stack[-1].append(value_584)
                                local_t2p_l608_0813a5c274_584 = value_584
                                _roots.scopes[-1].append(local_t2p_l608_0813a5c274_584)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_586 = local_t2p_l608_0813a5c274_584
                            value_587 = _Cell(value_586)
                            _stmt_stack[-1].append(value_587)
                            value_588 = local_t2p_l606_548bfca67e_571
                            value_589 = _Cell(value_588)
                            _stmt_stack[-1].append(value_589)
                            value_590 = local_t2p_l607_d1388aeabe_578
                            value_591 = _Cell(value_590)
                            _stmt_stack[-1].append(value_591)
                            with _roots.heap.scope_context:
                                try:
                                    value_592 = local_t2p_l559_2c535902bc_3.get()
                                    value_593 = _Cell(value_592)
                                    value_594 = _Vector([value_593], 1)
                                    local_t2p_l609_8eb6f84026_594 = _roots.bind(_Cell(value_594))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_596 = _roots.keep(local_t2p_l609_8eb6f84026_594)
                                value_597 = value_596
                            value_598 = _Cell(value_597)
                            _stmt_stack[-1].append(value_598)
                            value_599 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_587, value_589, value_591, value_598)
                            _stmt_stack[-1].append(value_599)
                            value_600 = value_599
                        local_t2p_l610_8fcb7e5587_600 = value_600
                        _roots.scopes[-1].append(local_t2p_l610_8fcb7e5587_600)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_602 = local_t2p_l610_8fcb7e5587_600
                    value_603 = _Cell(value_602)
                    _stmt_stack[-1].append(value_603)
                    value_604 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_603)
                    if value_604:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_606 = _Cell("Array")
                                _stmt_stack[-1].append(value_606)
                                value_607 = _Cell(True)
                                _stmt_stack[-1].append(value_607)
                                value_608 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_606, value_607)
                                _stmt_stack[-1].append(value_608)
                                local_t2p_l611_023b6f0a0f_608 = value_608
                                _roots.scopes[-1].append(local_t2p_l611_023b6f0a0f_608)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_610 = local_t2p_l611_023b6f0a0f_608
                                value_611 = _Cell(value_610)
                                _stmt_stack[-1].append(value_611)
                                value_612 = "isArray"
                                value_613 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_612,))
                                _stmt_stack[-1].append(value_613)
                                value_614 = _Cell(value_613)
                                _stmt_stack[-1].append(value_614)
                                value_615 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_611, value_614)
                                _stmt_stack[-1].append(value_615)
                                local_t2p_l612_762577214f_615 = value_615
                                _roots.scopes[-1].append(local_t2p_l612_762577214f_615)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_617 = local_t2p_l611_023b6f0a0f_608
                                value_618 = _Cell(value_617)
                                _stmt_stack[-1].append(value_618)
                                value_619 = local_t2p_l612_762577214f_615
                                value_620 = _Cell(value_619)
                                _stmt_stack[-1].append(value_620)
                                value_621 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_618, value_620)
                                _stmt_stack[-1].append(value_621)
                                local_t2p_l613_d8b1291d46_621 = value_621
                                _roots.scopes[-1].append(local_t2p_l613_d8b1291d46_621)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_623 = local_t2p_l613_d8b1291d46_621
                            value_624 = _Cell(value_623)
                            _stmt_stack[-1].append(value_624)
                            value_625 = local_t2p_l611_023b6f0a0f_608
                            value_626 = _Cell(value_625)
                            _stmt_stack[-1].append(value_626)
                            value_627 = local_t2p_l612_762577214f_615
                            value_628 = _Cell(value_627)
                            _stmt_stack[-1].append(value_628)
                            with _roots.heap.scope_context:
                                try:
                                    value_629 = local_t2p_l560_5d6fc149fa_4.get()
                                    value_630 = _Cell(value_629)
                                    value_631 = _Vector([value_630], 1)
                                    local_t2p_l614_a15f3c9119_631 = _roots.bind(_Cell(value_631))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_633 = _roots.keep(local_t2p_l614_a15f3c9119_631)
                                value_634 = value_633
                            value_635 = _Cell(value_634)
                            _stmt_stack[-1].append(value_635)
                            value_636 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_624, value_626, value_628, value_635)
                            _stmt_stack[-1].append(value_636)
                            value_637 = value_636
                        value_605 = value_637
                    else:
                        value_638 = local_t2p_l610_8fcb7e5587_600
                        value_605 = value_638
                    value_639 = _roots.keep(value_605)
                value_640 = _Cell(value_639)
                _stmt_stack[-1].append(value_640)
                value_641 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_640)
                if value_641:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_642 = _Cell("newArray")
                            _stmt_stack[-1].append(value_642)
                            value_643 = _Cell(False)
                            _stmt_stack[-1].append(value_643)
                            value_644 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_642, value_643)
                            _stmt_stack[-1].append(value_644)
                            local_t2p_l615_35d3ad9da5_644 = _roots.bind(_Cell(value_644))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            value_646 = local_t2p_l559_2c535902bc_3.get()
                            _stmt_stack[-1].append(value_646)
                            value_647 = _Cell(value_646)
                            _stmt_stack[-1].append(value_647)
                            value_648 = _Cell("length")
                            _stmt_stack[-1].append(value_648)
                            value_649 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_647, value_648)
                            _stmt_stack[-1].append(value_649)
                            value_650 = _Cell(value_649)
                            _stmt_stack[-1].append(value_650)
                            value_651 = local_t2p_l560_5d6fc149fa_4.get()
                            _stmt_stack[-1].append(value_651)
                            value_652 = _Cell(value_651)
                            _stmt_stack[-1].append(value_652)
                            value_653 = _Cell("length")
                            _stmt_stack[-1].append(value_653)
                            value_654 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_652, value_653)
                            _stmt_stack[-1].append(value_654)
                            value_655 = _Cell(value_654)
                            _stmt_stack[-1].append(value_655)
                            value_656 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_650, value_655)
                            value_657 = not (value_656)
                            value_658 = value_657
                            value_659 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_658,))
                            _stmt_stack[-1].append(value_659)
                            value_660 = _Cell(value_659)
                            _stmt_stack[-1].append(value_660)
                            value_661 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_660)
                            if value_661:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_662 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_662)
                                            local_t2p_l616_95e6760c10_662 = value_662
                                            _roots.scopes[-1].append(local_t2p_l616_95e6760c10_662)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_664 = local_t2p_l616_95e6760c10_662
                                            value_665 = _Cell(value_664)
                                            _stmt_stack[-1].append(value_665)
                                            value_666 = _Cell("valid")
                                            _stmt_stack[-1].append(value_666)
                                            value_667 = False
                                            value_668 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_667,))
                                            _stmt_stack[-1].append(value_668)
                                            value_669 = _Cell(value_668)
                                            _stmt_stack[-1].append(value_669)
                                            value_670 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_665, value_666, value_669)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_671 = local_t2p_l616_95e6760c10_662
                                            value_672 = _Cell(value_671)
                                            _stmt_stack[-1].append(value_672)
                                            value_673 = _Cell("mergeErrorPath")
                                            _stmt_stack[-1].append(value_673)
                                            def value_674():
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_675 = _Vector([], 0)
                                                        local_t2p_l617_d121c3d9aa_675 = _roots.bind(_Cell(value_675))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_677 = _roots.keep(local_t2p_l617_d121c3d9aa_675)
                                                    value_678 = value_677
                                                return value_678
                                            value_679 = _roots.keep(value_674())
                                            value_680 = _Cell(value_679)
                                            _stmt_stack[-1].append(value_680)
                                            value_681 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_680)
                                            _stmt_stack[-1].append(value_681)
                                            value_682 = _Cell(value_681)
                                            _stmt_stack[-1].append(value_682)
                                            value_683 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_672, value_673, value_682)
                                        value_684 = local_t2p_l616_95e6760c10_662
                                        value_685 = value_684
                                    raise _Return(value_685)
                            else:
                                pass
                        _stmt_stack.append([])
                        try:
                            value_686 = local_t2p_l615_35d3ad9da5_644.get()
                            _stmt_stack[-1].append(value_686)
                            value_687 = _Cell(value_686)
                            _stmt_stack[-1].append(value_687)
                            with _roots.heap.scope_context:
                                try:
                                    value_688 = _Vector([], 0)
                                    local_t2p_l618_d76d2823e2_688 = _roots.bind(_Cell(value_688))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_690 = _roots.keep(local_t2p_l618_d76d2823e2_688)
                                value_691 = value_690
                            value_692 = _Cell(value_691)
                            _stmt_stack[-1].append(value_692)
                            value_693 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_692)
                            _stmt_stack[-1].append(value_693)
                            value_694 = _Cell(value_693)
                            _stmt_stack[-1].append(value_694)
                            value_695 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_687, value_694)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        with _roots.heap.statement_context:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_696 = _Cell("index")
                                    _stmt_stack[-1].append(value_696)
                                    value_697 = _Cell(True)
                                    _stmt_stack[-1].append(value_697)
                                    value_698 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_696, value_697)
                                    _stmt_stack[-1].append(value_698)
                                    local_t2p_l619_1075a75d17_698 = _roots.bind(_Cell(value_698))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_700 = local_t2p_l619_1075a75d17_698.get()
                                    _stmt_stack[-1].append(value_700)
                                    value_701 = _Cell(value_700)
                                    _stmt_stack[-1].append(value_701)
                                    value_702 = 0.0
                                    value_703 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_702,))
                                    _stmt_stack[-1].append(value_703)
                                    value_704 = _Cell(value_703)
                                    _stmt_stack[-1].append(value_704)
                                    value_705 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_701, value_704)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_706 = local_t2p_l619_1075a75d17_698.get()
                                    _stmt_stack[-1].append(value_706)
                                    value_707 = _Cell(value_706)
                                    _stmt_stack[-1].append(value_707)
                                    value_708 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_707)
                                    _stmt_stack[-1].append(value_708)
                                    local_t2p_l619_1075a75d17_698.value = value_708
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                with _roots.heap.statement_context:
                                    while True:
                                        _stmt_stack.append([])
                                        try:
                                            value_709 = local_t2p_l619_1075a75d17_698.get()
                                            _stmt_stack[-1].append(value_709)
                                            value_710 = _Cell(value_709)
                                            _stmt_stack[-1].append(value_710)
                                            value_711 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_710)
                                            _stmt_stack[-1].append(value_711)
                                            value_712 = _Cell(value_711)
                                            _stmt_stack[-1].append(value_712)
                                            value_713 = local_t2p_l559_2c535902bc_3.get()
                                            _stmt_stack[-1].append(value_713)
                                            value_714 = _Cell(value_713)
                                            _stmt_stack[-1].append(value_714)
                                            value_715 = _Cell("length")
                                            _stmt_stack[-1].append(value_715)
                                            value_716 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_714, value_715)
                                            _stmt_stack[-1].append(value_716)
                                            value_717 = _Cell(value_716)
                                            _stmt_stack[-1].append(value_717)
                                            value_718 = _Cell("Lt")
                                            _stmt_stack[-1].append(value_718)
                                            value_719 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_712, value_717, value_718)
                                            value_720 = value_719
                                            value_721 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_720,))
                                            _stmt_stack[-1].append(value_721)
                                            value_722 = _Cell(value_721)
                                            _stmt_stack[-1].append(value_722)
                                            value_723 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_722)
                                            value_724 = value_723
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_724:
                                            break
                                        try:
                                            def value_725():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_726 = _Cell("itemA")
                                                        _stmt_stack[-1].append(value_726)
                                                        value_727 = _Cell(False)
                                                        _stmt_stack[-1].append(value_727)
                                                        value_728 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_726, value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        local_t2p_l620_e3a4465859_728 = value_728
                                                        _roots.scopes[-1].append(local_t2p_l620_e3a4465859_728)
                                                    with _roots.heap.statement_context:
                                                        value_730 = _Cell("itemB")
                                                        _stmt_stack[-1].append(value_730)
                                                        value_731 = _Cell(False)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_730, value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        local_t2p_l621_978a7447ec_732 = value_732
                                                        _roots.scopes[-1].append(local_t2p_l621_978a7447ec_732)
                                                    with _roots.heap.statement_context:
                                                        value_734 = _Cell("sharedValue")
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = _Cell(False)
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_734, value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        local_t2p_l622_45ac3b43a3_736 = value_736
                                                        _roots.scopes[-1].append(local_t2p_l622_45ac3b43a3_736)
                                                    with _roots.heap.statement_context:
                                                        value_738 = local_t2p_l620_e3a4465859_728
                                                        value_739 = _Cell(value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = local_t2p_l559_2c535902bc_3.get()
                                                        _stmt_stack[-1].append(value_740)
                                                        value_741 = _Cell(value_740)
                                                        _stmt_stack[-1].append(value_741)
                                                        value_742 = local_t2p_l619_1075a75d17_698.get()
                                                        _stmt_stack[-1].append(value_742)
                                                        value_743 = _Cell(value_742)
                                                        _stmt_stack[-1].append(value_743)
                                                        value_744 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_743)
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = _Cell(value_744)
                                                        _stmt_stack[-1].append(value_745)
                                                        value_746 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_741, value_745)
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = _Cell(value_746)
                                                        _stmt_stack[-1].append(value_747)
                                                        value_748 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_739, value_747)
                                                    with _roots.heap.statement_context:
                                                        value_749 = local_t2p_l621_978a7447ec_732
                                                        value_750 = _Cell(value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        value_751 = local_t2p_l560_5d6fc149fa_4.get()
                                                        _stmt_stack[-1].append(value_751)
                                                        value_752 = _Cell(value_751)
                                                        _stmt_stack[-1].append(value_752)
                                                        value_753 = local_t2p_l619_1075a75d17_698.get()
                                                        _stmt_stack[-1].append(value_753)
                                                        value_754 = _Cell(value_753)
                                                        _stmt_stack[-1].append(value_754)
                                                        value_755 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_754)
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = _Cell(value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        value_757 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_752, value_756)
                                                        _stmt_stack[-1].append(value_757)
                                                        value_758 = _Cell(value_757)
                                                        _stmt_stack[-1].append(value_758)
                                                        value_759 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_750, value_758)
                                                    with _roots.heap.statement_context:
                                                        value_760 = local_t2p_l622_45ac3b43a3_736
                                                        value_761 = _Cell(value_760)
                                                        _stmt_stack[-1].append(value_761)
                                                        value_762 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:57106")
                                                        _stmt_stack[-1].append(value_762)
                                                        value_763 = _Cell("mergeValues")
                                                        _stmt_stack[-1].append(value_763)
                                                        value_764 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_764)
                                                        value_765 = _Cell("function mergeValues(a, b) {\n    // const aType = parse.t(a);\n    // const bType = parse.t(b);\n    if (a === b) {\n        return { valid: true, data: a };\n    }\n    if (a instanceof Date && b instanceof Date && +a === +b) {\n        return { valid: true, data: a };\n    }\n    if (util.isPlainObject(a) && util.isPlainObject(b)) {\n        const bKeys = Object.keys(b);\n        const sharedKeys = Object.keys(a).filter((key) => bKeys.indexOf(key) !== -1);\n        const newObj = { ...a, ...b };\n        if (Object.prototype.hasOwnProperty.call(newObj, \"__proto__\"))\n            delete newObj.__proto__;\n        for (const key of sharedKeys) {\n            if (key === \"__proto__\")\n                continue;\n            const sharedValue = mergeValues(a[key], b[key]);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [key, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newObj[key] = sharedValue.data;\n        }\n        return { valid: true, data: newObj };\n    }\n    if (Array.isArray(a) && Array.isArray(b)) {\n        if (a.length !== b.length) {\n            return { valid: false, mergeErrorPath: [] };\n        }\n        const newArray = [];\n        for (let index = 0; index < a.length; index++) {\n            const itemA = a[index];\n            const itemB = b[index];\n            const sharedValue = mergeValues(itemA, itemB);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [index, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newArray.push(sharedValue.data);\n        }\n        return { valid: true, data: newArray };\n    }\n    return { valid: false, mergeErrorPath: [] };\n}")
                                                        _stmt_stack[-1].append(value_765)
                                                        value_766 = _Cell(True)
                                                        _stmt_stack[-1].append(value_766)
                                                        value_767 = _Cell(True)
                                                        _stmt_stack[-1].append(value_767)
                                                        def value_768():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_768()
                                                            return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b), (state, ))
                                                        value_769 = _roots.keep(value_768())
                                                        value_770 = _Cell(value_769)
                                                        _stmt_stack[-1].append(value_770)
                                                        value_771 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_762, value_763, value_764, value_765, value_766, value_767, value_770)
                                                        _stmt_stack[-1].append(value_771)
                                                        value_772 = _Cell(value_771)
                                                        _stmt_stack[-1].append(value_772)
                                                        value_773 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_773)
                                                        value_774 = _Cell(value_773)
                                                        _stmt_stack[-1].append(value_774)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_775 = local_t2p_l620_e3a4465859_728
                                                                value_776 = _Cell(value_775)
                                                                _stmt_stack[-1].append(value_776)
                                                                value_777 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_776)
                                                                _stmt_stack[-1].append(value_777)
                                                                value_778 = _Cell(value_777)
                                                                _stmt_stack[-1].append(value_778)
                                                                value_779 = local_t2p_l621_978a7447ec_732
                                                                value_780 = _Cell(value_779)
                                                                _stmt_stack[-1].append(value_780)
                                                                value_781 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_780)
                                                                _stmt_stack[-1].append(value_781)
                                                                value_782 = _Cell(value_781)
                                                                _stmt_stack[-1].append(value_782)
                                                                value_783 = _roots.keep(_Vector([value_778, value_782], 2))
                                                                local_t2p_l623_9ee99d117b_783 = _roots.bind(_Cell(value_783))
                                                            value_785 = _roots.keep(local_t2p_l623_9ee99d117b_783)
                                                            value_786 = value_785
                                                        value_787 = _Cell(value_786)
                                                        _stmt_stack[-1].append(value_787)
                                                        value_788 = _Cell("mergeValues")
                                                        _stmt_stack[-1].append(value_788)
                                                        value_789 = _Cell(True)
                                                        _stmt_stack[-1].append(value_789)
                                                        value_790 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_772, value_774, value_787, value_788, value_789)
                                                        _stmt_stack[-1].append(value_790)
                                                        value_791 = _Cell(value_790)
                                                        _stmt_stack[-1].append(value_791)
                                                        value_792 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_761, value_791)
                                                    with _roots.heap.statement_context:
                                                        value_793 = local_t2p_l622_45ac3b43a3_736
                                                        value_794 = _Cell(value_793)
                                                        _stmt_stack[-1].append(value_794)
                                                        value_795 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_794)
                                                        _stmt_stack[-1].append(value_795)
                                                        value_796 = _Cell(value_795)
                                                        _stmt_stack[-1].append(value_796)
                                                        value_797 = _Cell("valid")
                                                        _stmt_stack[-1].append(value_797)
                                                        value_798 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_796, value_797)
                                                        _stmt_stack[-1].append(value_798)
                                                        value_799 = _Cell(value_798)
                                                        _stmt_stack[-1].append(value_799)
                                                        value_800 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_799)
                                                        value_801 = not (value_800)
                                                        value_802 = value_801
                                                        value_803 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_802,))
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = _Cell(value_803)
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_804)
                                                        if value_805:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_806 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                                                        _stmt_stack[-1].append(value_806)
                                                                        local_t2p_l624_a8286437f2_806 = value_806
                                                                        _roots.scopes[-1].append(local_t2p_l624_a8286437f2_806)
                                                                    with _roots.heap.statement_context:
                                                                        value_808 = local_t2p_l624_a8286437f2_806
                                                                        value_809 = _Cell(value_808)
                                                                        _stmt_stack[-1].append(value_809)
                                                                        value_810 = _Cell("valid")
                                                                        _stmt_stack[-1].append(value_810)
                                                                        value_811 = False
                                                                        value_812 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_811,))
                                                                        _stmt_stack[-1].append(value_812)
                                                                        value_813 = _Cell(value_812)
                                                                        _stmt_stack[-1].append(value_813)
                                                                        value_814 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_809, value_810, value_813)
                                                                    with _roots.heap.statement_context:
                                                                        value_815 = local_t2p_l624_a8286437f2_806
                                                                        value_816 = _Cell(value_815)
                                                                        _stmt_stack[-1].append(value_816)
                                                                        value_817 = _Cell("mergeErrorPath")
                                                                        _stmt_stack[-1].append(value_817)
                                                                        with _roots.heap.scope_context:
                                                                            try:
                                                                                value_818 = _Vector([], 0)
                                                                                local_t2p_l625_0c37b66775_818 = _roots.bind(_Cell(value_818))
                                                                            finally:
                                                                                if _stmt_heap.tables:
                                                                                    _stmt_heap.work += 1
                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                        _stmt_heap.collect()
                                                                            with _roots.heap.statement_context:
                                                                                value_820 = local_t2p_l625_0c37b66775_818.get()
                                                                                _stmt_stack[-1].append(value_820)
                                                                                value_821 = local_t2p_l619_1075a75d17_698.get()
                                                                                _stmt_stack[-1].append(value_821)
                                                                                value_822 = _Cell(value_821)
                                                                                _stmt_stack[-1].append(value_822)
                                                                                value_823 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_822)
                                                                                _stmt_stack[-1].append(value_823)
                                                                                value_824 = value_820.capacity
                                                                                try:
                                                                                    value_820.cells.append(_Cell(value_823))
                                                                                    value_825 = len(value_820.cells)
                                                                                    value_820.capacity = value_824 if value_825 <= value_824 else max(value_825, max(1, value_824 * 2))
                                                                                    if value_820.capacity != value_824:
                                                                                        value_820.owner = object()
                                                                                except (MemoryError, OverflowError):
                                                                                    raise PortableFault(1, None)
                                                                            with _roots.heap.statement_context:
                                                                                value_826 = _roots.keep(local_t2p_l625_0c37b66775_818)
                                                                                value_827 = _Cell(value_826)
                                                                                _stmt_stack[-1].append(value_827)
                                                                                value_828 = local_t2p_l622_45ac3b43a3_736
                                                                                value_829 = _Cell(value_828)
                                                                                _stmt_stack[-1].append(value_829)
                                                                                value_830 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_829)
                                                                                _stmt_stack[-1].append(value_830)
                                                                                value_831 = _Cell(value_830)
                                                                                _stmt_stack[-1].append(value_831)
                                                                                value_832 = _Cell("mergeErrorPath")
                                                                                _stmt_stack[-1].append(value_832)
                                                                                value_833 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_831, value_832)
                                                                                _stmt_stack[-1].append(value_833)
                                                                                value_834 = _Cell(value_833)
                                                                                _stmt_stack[-1].append(value_834)
                                                                                value_835 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_827, value_834)
                                                                            value_836 = _roots.keep(local_t2p_l625_0c37b66775_818)
                                                                            value_837 = value_836
                                                                        value_838 = _Cell(value_837)
                                                                        _stmt_stack[-1].append(value_838)
                                                                        value_839 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_838)
                                                                        _stmt_stack[-1].append(value_839)
                                                                        value_840 = _Cell(value_839)
                                                                        _stmt_stack[-1].append(value_840)
                                                                        value_841 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_816, value_817, value_840)
                                                                    value_842 = local_t2p_l624_a8286437f2_806
                                                                    value_843 = value_842
                                                                raise _Return(value_843)
                                                        else:
                                                            pass
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_844 = local_t2p_l615_35d3ad9da5_644.get()
                                                                _stmt_stack[-1].append(value_844)
                                                                value_845 = _Cell(value_844)
                                                                _stmt_stack[-1].append(value_845)
                                                                value_846 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_845)
                                                                _stmt_stack[-1].append(value_846)
                                                                local_t2p_l626_61cc1c48af_846 = value_846
                                                                _roots.scopes[-1].append(local_t2p_l626_61cc1c48af_846)
                                                            with _roots.heap.statement_context:
                                                                value_848 = local_t2p_l626_61cc1c48af_846
                                                                value_849 = _Cell(value_848)
                                                                _stmt_stack[-1].append(value_849)
                                                                value_850 = "push"
                                                                value_851 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_850,))
                                                                _stmt_stack[-1].append(value_851)
                                                                value_852 = _Cell(value_851)
                                                                _stmt_stack[-1].append(value_852)
                                                                value_853 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_849, value_852)
                                                                _stmt_stack[-1].append(value_853)
                                                                local_t2p_l627_ec02110cf1_853 = value_853
                                                                _roots.scopes[-1].append(local_t2p_l627_ec02110cf1_853)
                                                            with _roots.heap.statement_context:
                                                                value_855 = local_t2p_l626_61cc1c48af_846
                                                                value_856 = _Cell(value_855)
                                                                _stmt_stack[-1].append(value_856)
                                                                value_857 = local_t2p_l627_ec02110cf1_853
                                                                value_858 = _Cell(value_857)
                                                                _stmt_stack[-1].append(value_858)
                                                                value_859 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_856, value_858)
                                                                _stmt_stack[-1].append(value_859)
                                                                local_t2p_l628_7e537a3793_859 = value_859
                                                                _roots.scopes[-1].append(local_t2p_l628_7e537a3793_859)
                                                            value_861 = local_t2p_l628_7e537a3793_859
                                                            value_862 = _Cell(value_861)
                                                            _stmt_stack[-1].append(value_862)
                                                            value_863 = local_t2p_l626_61cc1c48af_846
                                                            value_864 = _Cell(value_863)
                                                            _stmt_stack[-1].append(value_864)
                                                            value_865 = local_t2p_l627_ec02110cf1_853
                                                            value_866 = _Cell(value_865)
                                                            _stmt_stack[-1].append(value_866)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_867 = local_t2p_l622_45ac3b43a3_736
                                                                    value_868 = _Cell(value_867)
                                                                    _stmt_stack[-1].append(value_868)
                                                                    value_869 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_868)
                                                                    _stmt_stack[-1].append(value_869)
                                                                    value_870 = _Cell(value_869)
                                                                    _stmt_stack[-1].append(value_870)
                                                                    value_871 = _Cell("data")
                                                                    _stmt_stack[-1].append(value_871)
                                                                    value_872 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_870, value_871)
                                                                    _stmt_stack[-1].append(value_872)
                                                                    value_873 = _Cell(value_872)
                                                                    _stmt_stack[-1].append(value_873)
                                                                    value_874 = _roots.keep(_Vector([value_873], 1))
                                                                    local_t2p_l629_84820646ce_874 = _roots.bind(_Cell(value_874))
                                                                value_876 = _roots.keep(local_t2p_l629_84820646ce_874)
                                                                value_877 = value_876
                                                            value_878 = _Cell(value_877)
                                                            _stmt_stack[-1].append(value_878)
                                                            value_879 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_862, value_864, value_866, value_878)
                                                            _stmt_stack[-1].append(value_879)
                                                            value_880 = value_879
                                            value_725()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_881():
                                                _stmt_stack.append([])
                                                try:
                                                    value_882 = local_t2p_l619_1075a75d17_698.get()
                                                    _stmt_stack[-1].append(value_882)
                                                    value_883 = _Cell(value_882)
                                                    _stmt_stack[-1].append(value_883)
                                                    value_884 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_883)
                                                    _stmt_stack[-1].append(value_884)
                                                    local_t2p_l619_1075a75d17_698.value = value_884
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_885 = local_t2p_l619_1075a75d17_698.get()
                                                            _stmt_stack[-1].append(value_885)
                                                            value_886 = _Cell(value_885)
                                                            _stmt_stack[-1].append(value_886)
                                                            value_887 = _Cell("index")
                                                            _stmt_stack[-1].append(value_887)
                                                            value_888 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_886, value_887)
                                                            _stmt_stack[-1].append(value_888)
                                                            value_889 = _Cell(value_888)
                                                            _stmt_stack[-1].append(value_889)
                                                            value_890 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_889)
                                                            _stmt_stack[-1].append(value_890)
                                                            local_t2p_l630_3cf3c6f06c_890 = value_890
                                                            _roots.scopes[-1].append(local_t2p_l630_3cf3c6f06c_890)
                                                        with _roots.heap.statement_context:
                                                            value_892 = local_t2p_l630_3cf3c6f06c_890
                                                            value_893 = _Cell(value_892)
                                                            _stmt_stack[-1].append(value_893)
                                                            value_894 = _Cell(1.0)
                                                            _stmt_stack[-1].append(value_894)
                                                            value_895 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_893, value_894)
                                                            _stmt_stack[-1].append(value_895)
                                                            local_t2p_l631_a651988f89_895 = value_895
                                                            _roots.scopes[-1].append(local_t2p_l631_a651988f89_895)
                                                        with _roots.heap.statement_context:
                                                            value_897 = local_t2p_l619_1075a75d17_698.get()
                                                            _stmt_stack[-1].append(value_897)
                                                            value_898 = _Cell(value_897)
                                                            _stmt_stack[-1].append(value_898)
                                                            value_899 = local_t2p_l631_a651988f89_895
                                                            value_900 = _Cell(value_899)
                                                            _stmt_stack[-1].append(value_900)
                                                            value_901 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_898, value_900)
                                                        value_902 = local_t2p_l630_3cf3c6f06c_890
                                                        value_903 = value_902
                                            value_881()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_904 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_904)
                                    local_t2p_l632_8be0073996_904 = value_904
                                    _roots.scopes[-1].append(local_t2p_l632_8be0073996_904)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_906 = local_t2p_l632_8be0073996_904
                                    value_907 = _Cell(value_906)
                                    _stmt_stack[-1].append(value_907)
                                    value_908 = _Cell("valid")
                                    _stmt_stack[-1].append(value_908)
                                    value_909 = True
                                    value_910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_909,))
                                    _stmt_stack[-1].append(value_910)
                                    value_911 = _Cell(value_910)
                                    _stmt_stack[-1].append(value_911)
                                    value_912 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_907, value_908, value_911)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_913 = local_t2p_l632_8be0073996_904
                                    value_914 = _Cell(value_913)
                                    _stmt_stack[-1].append(value_914)
                                    value_915 = _Cell("data")
                                    _stmt_stack[-1].append(value_915)
                                    value_916 = local_t2p_l615_35d3ad9da5_644.get()
                                    _stmt_stack[-1].append(value_916)
                                    value_917 = _Cell(value_916)
                                    _stmt_stack[-1].append(value_917)
                                    value_918 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_917)
                                    _stmt_stack[-1].append(value_918)
                                    value_919 = _Cell(value_918)
                                    _stmt_stack[-1].append(value_919)
                                    value_920 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_914, value_915, value_919)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_921 = local_t2p_l632_8be0073996_904
                                value_922 = value_921
                            raise _Return(value_922)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                else:
                    pass
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_923 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_923)
                        local_t2p_l633_e0a42c7c9f_923 = value_923
                        _roots.scopes[-1].append(local_t2p_l633_e0a42c7c9f_923)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_925 = local_t2p_l633_e0a42c7c9f_923
                        value_926 = _Cell(value_925)
                        _stmt_stack[-1].append(value_926)
                        value_927 = _Cell("valid")
                        _stmt_stack[-1].append(value_927)
                        value_928 = False
                        value_929 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_928,))
                        _stmt_stack[-1].append(value_929)
                        value_930 = _Cell(value_929)
                        _stmt_stack[-1].append(value_930)
                        value_931 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_926, value_927, value_930)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_932 = local_t2p_l633_e0a42c7c9f_923
                        value_933 = _Cell(value_932)
                        _stmt_stack[-1].append(value_933)
                        value_934 = _Cell("mergeErrorPath")
                        _stmt_stack[-1].append(value_934)
                        with _roots.heap.scope_context:
                            try:
                                value_935 = _Vector([], 0)
                                local_t2p_l634_a026369f9e_935 = _roots.bind(_Cell(value_935))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_937 = _roots.keep(local_t2p_l634_a026369f9e_935)
                            value_938 = value_937
                        value_939 = _Cell(value_938)
                        _stmt_stack[-1].append(value_939)
                        value_940 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_939)
                        _stmt_stack[-1].append(value_940)
                        value_941 = _Cell(value_940)
                        _stmt_stack[-1].append(value_941)
                        value_942 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_933, value_934, value_941)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_943 = local_t2p_l633_e0a42c7c9f_923
                    value_944 = value_943
                raise _Return(value_944)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_945 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_945)
                raise _Return(value_945)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca(state, local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4, local_t2p_l1482_aa6db7a8dd_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca, unit_6b0841f9b1e1, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c0e2268ca = True
    with state._heap.frame(state, (local_t2p_l1477_e6f7eae089_0, local_t2p_l1478_9de4f182bf_1, local_t2p_l1479_a540d97b25_2, local_t2p_l1480_981f205935_3, local_t2p_l1481_4fb054f1df_4, local_t2p_l1482_aa6db7a8dd_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1482_aa6db7a8dd_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("nextLen_2256")
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l1482_aa6db7a8dd_5.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncValue_8697____add93f7c70(state, value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncInitialize_6860___c134219cba(state, value_8, value_9, value_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l1482_aa6db7a8dd_5.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1477_e6f7eae089_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1478_9de4f182bf_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1479_a540d97b25_2.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1480_981f205935_3.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l1481_4fb054f1df_4.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                def value_27(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_45d6f9298b(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_28 = capture0.get()
                        value_29 = _Cell(value_28)
                        value_30 = capture1.get()
                        value_31 = _storage._copy_e18b50ad06c684(value_30, True)
                        value_32 = _Cell(value_31)
                        value_33 = capture2.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture3.get()
                        value_36 = _Cell(value_35)
                        value_37 = capture4.get()
                        value_38 = _Cell(value_37)
                        return value_27(value_29, value_32, value_34, value_36, value_38)
                    return _Function(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_45d6f9298b, invoke, clone, state._function_code(unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_45d6f9298b), (state, capture0, capture1, capture2, capture3, capture4,))
                value_39 = _roots.keep(value_27(value_18, value_20, value_22, value_24, value_26))
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_16, value_40)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1(state, local_t2p_l1501_29f929da22_0, local_t2p_l1502_4282b984c5_1, local_t2p_l1503_c15165fe78_2, local_t2p_l1504_5bcf5dec1c_3, local_t2p_l1505_d5ef840ef8_4, local_t2p_l1506_64be332e84_5) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1, unit_2128f912f635, unit_a28d0c353178
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1b0616e0f1 = True
    with state._heap.frame(state, (local_t2p_l1501_29f929da22_0, local_t2p_l1502_4282b984c5_1, local_t2p_l1503_c15165fe78_2, local_t2p_l1504_5bcf5dec1c_3, local_t2p_l1505_d5ef840ef8_4, local_t2p_l1506_64be332e84_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l1506_64be332e84_5.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell("nextLen_2256")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("nextLen")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncFresh_5308____4cc5b81616(state, value_8, value_9, value_10, value_11)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_13 = local_t2p_l1506_64be332e84_5.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l1501_29f929da22_0.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l1502_4282b984c5_1.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l1503_c15165fe78_2.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l1504_5bcf5dec1c_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l1505_d5ef840ef8_4.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                def value_25(capture0, capture1, capture2, capture3, capture4):
                    def invoke(argument5):
                        return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5))
                    def clone():
                        value_26 = capture0.get()
                        value_27 = _Cell(value_26)
                        value_28 = capture1.get()
                        value_29 = _storage._copy_e18b50ad06c684(value_28, True)
                        value_30 = _Cell(value_29)
                        value_31 = capture2.get()
                        value_32 = _Cell(value_31)
                        value_33 = capture3.get()
                        value_34 = _Cell(value_33)
                        value_35 = capture4.get()
                        value_36 = _Cell(value_35)
                        return value_25(value_27, value_30, value_32, value_34, value_36)
                    return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_8f652cabd9), (state, capture0, capture1, capture2, capture3, capture4,))
                value_37 = _roots.keep(value_25(value_16, value_18, value_20, value_22, value_24))
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_14, value_38)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1623237bab = False
def fn____npm_cache_packages_e149b34141797f1bdf_1623237bab(state, local_t2p_l1860_88df748d5e_0) -> None:
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1623237bab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1623237bab, unit_31a6101285ef, unit_3d0c4d3b503e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1623237bab:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1623237bab = True
    with state._heap.frame(state, (local_t2p_l1860_88df748d5e_0,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_2 = local_t2p_l1860_88df748d5e_0.get()
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(value_2)
                _stmt_stack[-1].append(value_3)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_4 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                        _stmt_stack[-1].append(value_4)
                        local_t2p_l1861_7f3083a11d_4 = value_4
                        _roots.scopes[-1].append(local_t2p_l1861_7f3083a11d_4)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_6 = local_t2p_l1861_7f3083a11d_4
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("async")
                        _stmt_stack[-1].append(value_8)
                        value_9 = True
                        value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_9,))
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_7, value_8, value_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_13 = local_t2p_l1861_7f3083a11d_4
                    value_14 = value_13
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncSetValue_8875____c00cfb70de(state, value_3, value_15)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_17 = local_t2p_l1860_88df748d5e_0.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                def value_19():
                    def invoke(argument0):
                        return unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_915d95b123(state, _Cell(argument0))
                    def clone():
                        return value_19()
                    return _Function(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_915d95b123, invoke, clone, state._function_code(unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_915d95b123), (state, ))
                value_20 = _roots.keep(value_19())
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncGoto_8974____f201beb606(state, value_18, value_21)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4(state, local_t2p_l2036_27cc9f395a_0, local_t2p_l2037_9cbfb3c1ef_1, local_t2p_l2038_28969877e9_2, local_t2p_l2039_f8881fe749_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8f9c24cde4 = True
    with state._heap.frame(state, (local_t2p_l2036_27cc9f395a_0, local_t2p_l2037_9cbfb3c1ef_1, local_t2p_l2038_28969877e9_2, local_t2p_l2039_f8881fe749_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2037_9cbfb3c1ef_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2039_f8881fe749_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2036_27cc9f395a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2039_f8881fe749_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2039_f8881fe749_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_fb2c0b942d(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_785c804f78 = False
def fn____npm_cache_packages_e149b34141797f1bdf_785c804f78(state, local_t2p_l2264_adfcef743e_0, local_t2p_l2265_6a80d3f0f1_1, local_t2p_l2266_ea174b0837_2, local_t2p_l2267_4ea27f0f15_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_785c804f78"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_785c804f78, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_785c804f78:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_785c804f78 = True
    with state._heap.frame(state, (local_t2p_l2264_adfcef743e_0, local_t2p_l2265_6a80d3f0f1_1, local_t2p_l2266_ea174b0837_2, local_t2p_l2267_4ea27f0f15_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2267_4ea27f0f15_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2264_adfcef743e_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2265_6a80d3f0f1_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2267_4ea27f0f15_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2267_4ea27f0f15_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_e2781cf38b(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_072e219176 = False
def fn____npm_cache_packages_e149b34141797f1bdf_072e219176(state, local_t2p_l2466_3e6af022c2_0, local_t2p_l2467_37015ba4b4_1, local_t2p_l2468_49bea95f7b_2, local_t2p_l2469_0abe71dbcf_3, local_t2p_l2470_7d04291b05_4, local_t2p_l2471_eb2834472f_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_072e219176"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_072e219176, unit_232313f05355, unit_267b7e6535c3, unit_3d0c4d3b503e, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_072e219176:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_072e219176 = True
    with state._heap.frame(state, (local_t2p_l2466_3e6af022c2_0, local_t2p_l2467_37015ba4b4_1, local_t2p_l2468_49bea95f7b_2, local_t2p_l2469_0abe71dbcf_3, local_t2p_l2470_7d04291b05_4, local_t2p_l2471_eb2834472f_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:17932")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("isValidBase64")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(1.0)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("function isValidBase64(data) {\n    if (data === \"\")\n        return true;\n    // atob ignores whitespace, so reject it up front.\n    if (/\\s/.test(data))\n        return false;\n    if (data.length % 4 !== 0)\n        return false;\n    try {\n        // @ts-ignore\n        atob(data);\n        return true;\n    }\n    catch {\n        return false;\n    }\n}")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(True)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                def value_13():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_13()
                    return _Function(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba, invoke, clone, state._function_code(unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_15cb874eba), (state, ))
                value_14 = _roots.keep(value_13())
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_7, value_8, value_9, value_10, value_11, value_12, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l2471_eb2834472f_5.get()
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell("value")
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_21, value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = _roots.keep(_Vector([value_24], 1))
                        local_t2p_l2472_1dd63f55ca_25 = _roots.bind(_Cell(value_25))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = _roots.keep(local_t2p_l2472_1dd63f55ca_25)
                    value_28 = value_27
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("isValidBase64")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(True)
                _stmt_stack[-1].append(value_31)
                value_32 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_17, value_19, value_29, value_30, value_31)
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_33)
                if value_34:
                    try:
                        value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_35)
                        return value_35
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_36 = local_t2p_l2471_eb2834472f_5.get()
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("issues")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l2473_648257109e_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l2473_648257109e_39)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2473_648257109e_39
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = "push"
                        value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_42, value_45)
                        _stmt_stack[-1].append(value_46)
                        local_t2p_l2474_9d82f96cae_46 = value_46
                        _roots.scopes[-1].append(local_t2p_l2474_9d82f96cae_46)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_48 = local_t2p_l2473_648257109e_39
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = local_t2p_l2474_9d82f96cae_46
                        value_51 = _Cell(value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_49, value_51)
                        _stmt_stack[-1].append(value_52)
                        local_t2p_l2475_4c16e8c6e2_52 = value_52
                        _roots.scopes[-1].append(local_t2p_l2475_4c16e8c6e2_52)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_54 = local_t2p_l2475_4c16e8c6e2_52
                    value_55 = _Cell(value_54)
                    _stmt_stack[-1].append(value_55)
                    value_56 = local_t2p_l2473_648257109e_39
                    value_57 = _Cell(value_56)
                    _stmt_stack[-1].append(value_57)
                    value_58 = local_t2p_l2474_9d82f96cae_46
                    value_59 = _Cell(value_58)
                    _stmt_stack[-1].append(value_59)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_60 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_60)
                                    local_t2p_l2476_09940a1f15_60 = value_60
                                    _roots.scopes[-1].append(local_t2p_l2476_09940a1f15_60)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_62 = local_t2p_l2476_09940a1f15_60
                                    value_63 = _Cell(value_62)
                                    _stmt_stack[-1].append(value_63)
                                    value_64 = _Cell("code")
                                    _stmt_stack[-1].append(value_64)
                                    value_65 = "invalid_format"
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_67)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_69 = local_t2p_l2476_09940a1f15_60
                                    value_70 = _Cell(value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell("format")
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = "base64"
                                    value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_74)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_76 = local_t2p_l2476_09940a1f15_60
                                    value_77 = _Cell(value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell("input")
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l2471_eb2834472f_5.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell("value")
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_80, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_77, value_78, value_83)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_85 = local_t2p_l2476_09940a1f15_60
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell("inst")
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = local_t2p_l2466_3e6af022c2_0.get()
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_86, value_87, value_89)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_91 = local_t2p_l2476_09940a1f15_60
                                    value_92 = _Cell(value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell("continue")
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = local_t2p_l2467_37015ba4b4_1.get()
                                    _stmt_stack[-1].append(value_94)
                                    value_95 = _Cell(value_94)
                                    _stmt_stack[-1].append(value_95)
                                    value_96 = _Cell("abort")
                                    _stmt_stack[-1].append(value_96)
                                    value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                                    _stmt_stack[-1].append(value_97)
                                    value_98 = _Cell(value_97)
                                    _stmt_stack[-1].append(value_98)
                                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                                    value_100 = not (value_99)
                                    value_101 = value_100
                                    value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_101,))
                                    _stmt_stack[-1].append(value_102)
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_92, value_93, value_103)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_105 = local_t2p_l2476_09940a1f15_60
                                value_106 = value_105
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _roots.keep(_Vector([value_107], 1))
                            local_t2p_l2477_e40d9d8c69_108 = _roots.bind(_Cell(value_108))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_110 = _roots.keep(local_t2p_l2477_e40d9d8c69_108)
                        value_111 = value_110
                    value_112 = _Cell(value_111)
                    _stmt_stack[-1].append(value_112)
                    value_113 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_55, value_57, value_59, value_112)
                    _stmt_stack[-1].append(value_113)
                    value_114 = value_113
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_115)
                return value_115
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f = False
def fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f(state, local_t2p_l2550_631005aba6_0, local_t2p_l2551_8c75d7a2aa_1, local_t2p_l2552_532de5ce98_2, local_t2p_l2553_eb9a87f8f5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f, unit_3d8dc11f01f2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_5 as unit_3d8dc11f01f2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_b02af2267f = True
    with state._heap.frame(state, (local_t2p_l2550_631005aba6_0, local_t2p_l2551_8c75d7a2aa_1, local_t2p_l2552_532de5ce98_2, local_t2p_l2553_eb9a87f8f5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2553_eb9a87f8f5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2550_631005aba6_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2551_8c75d7a2aa_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2553_eb9a87f8f5_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2553_eb9a87f8f5_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3d8dc11f01f2.fn____npm_cache_packages_e149b34141797f1bdf_0cf7607846(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da = False
def fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da(state, local_t2p_l2843_3e13e3fdcc_0, local_t2p_l2844_52f5119ac8_1, local_t2p_l2845_44f7e27253_2, local_t2p_l2846_5d05969dbe_3, local_t2p_l2847_1a874daf27_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da, unit_0fd696333616, unit_4d89f1d7a209, unit_571c9e1ba29a, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da:
        from pcc_npm_zod.units.v4.core import regexes_101d5256ec as unit_0fd696333616
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_2 as unit_571c9e1ba29a
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a66398a4da = True
    with state._heap.frame(state, (local_t2p_l2843_3e13e3fdcc_0, local_t2p_l2844_52f5119ac8_1, local_t2p_l2845_44f7e27253_2, local_t2p_l2846_5d05969dbe_3, local_t2p_l2847_1a874daf27_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2848_528ff7f745_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2848_528ff7f745_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2848_528ff7f745_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2849_08d6962231_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2849_08d6962231_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2848_528ff7f745_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2849_08d6962231_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2850_d0c9530586_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2850_d0c9530586_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2850_d0c9530586_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2848_528ff7f745_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2849_08d6962231_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2846_5d05969dbe_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2847_1a874daf27_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2851_bdb525e834_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2851_bdb525e834_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2846_5d05969dbe_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2852_530140f03a_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2852_530140f03a_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_46 = "pattern"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2853_07ca7b0b3b_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2853_07ca7b0b3b_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_9c2d3e7814.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell("boolean")
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                            _stmt_stack[-1].append(value_54)
                            local_t2p_l2854_057b14c808_54 = value_54
                            _roots.scopes[-1].append(local_t2p_l2854_057b14c808_54)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2852_530140f03a_44
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2853_07ca7b0b3b_47
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2854_057b14c808_54
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(True)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_57, value_59, value_61, value_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_64 = local_t2p_l2854_057b14c808_54
                        value_65 = value_64
                    value_66 = _roots.keep(value_65)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_67 = local_t2p_l2846_5d05969dbe_3.get()
                        _stmt_stack[-1].append(value_67)
                        value_68 = _Cell(value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell("_zod")
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l2855_6f52219a3d_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2855_6f52219a3d_70)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_72 = "parse"
                        value_73 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_72,))
                        local_t2p_l2856_5d0ed34e59_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l2856_5d0ed34e59_73)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(2.0)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("(payload, _ctx) => {\n        if (def.coerce)\n            try {\n                payload.value = Boolean(payload.value);\n            }\n            catch (_) { }\n        const input = payload.value;\n        if (typeof input === \"boolean\")\n            return payload;\n        payload.issues.push({\n            expected: \"boolean\",\n            code: \"invalid_type\",\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l2846_5d05969dbe_3.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l2847_1a874daf27_4.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            def value_84(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_85 = capture0.get()
                                    value_86 = _storage._copy_e18b50ad06c684(value_85, True)
                                    value_87 = _Cell(value_86)
                                    value_88 = capture1.get()
                                    value_89 = _storage._copy_e18b50ad06c684(value_88, True)
                                    value_90 = _Cell(value_89)
                                    return value_84(value_87, value_90)
                                return _Function(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4, invoke, clone, state._function_code(unit_571c9e1ba29a.fn____npm_cache_packages_e149b34141797f1bdf_dce8c532b4), (state, capture0, capture1,))
                            value_91 = _roots.keep(value_84(value_81, value_83))
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_75, value_76, value_77, value_78, value_79, value_92)
                            _stmt_stack[-1].append(value_93)
                            local_t2p_l2857_f78e45654b_93 = value_93
                            _roots.scopes[-1].append(local_t2p_l2857_f78e45654b_93)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_95 = local_t2p_l2855_6f52219a3d_70
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = local_t2p_l2856_5d0ed34e59_73
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = local_t2p_l2857_f78e45654b_93
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(True)
                            _stmt_stack[-1].append(value_101)
                            value_102 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_96, value_98, value_100, value_101)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_103 = local_t2p_l2857_f78e45654b_93
                        value_104 = value_103
                    value_105 = _roots.keep(value_104)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_106)
                return value_106
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18(state, local_t2p_l2862_12b3516db0_0, local_t2p_l2863_f6417a77c1_1, local_t2p_l2864_eb82e885b4_2, local_t2p_l2865_2f44a2d4a9_3, local_t2p_l2866_fc3f3a72d8_4, local_t2p_l2867_8f9bdcf0d5_5, local_t2p_l2868_b317765c19_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18 = True
    with state._heap.frame(state, (local_t2p_l2862_12b3516db0_0, local_t2p_l2863_f6417a77c1_1, local_t2p_l2864_eb82e885b4_2, local_t2p_l2865_2f44a2d4a9_3, local_t2p_l2866_fc3f3a72d8_4, local_t2p_l2867_8f9bdcf0d5_5, local_t2p_l2868_b317765c19_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                value_8 = local_t2p_l2863_f6417a77c1_1.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("coerce")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_12)
                if value_13:
                    with _roots.heap.statement_context:
                        value_14 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_16 = local_t2p_l2867_8f9bdcf0d5_5.get()
                                            local_t2p_l2869_ddd0305f97_16 = _roots.bind(_Cell(value_16))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        try:
                                            value_18 = "value"
                                            value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                                            local_t2p_l2870_2aee5315ee_19 = _roots.bind(_Cell(value_19))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        def value_21():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_22 = _Cell("BigInt")
                                                    _stmt_stack[-1].append(value_22)
                                                    value_23 = _Cell(True)
                                                    _stmt_stack[-1].append(value_23)
                                                    value_24 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_22, value_23)
                                                    _stmt_stack[-1].append(value_24)
                                                    value_25 = _Cell(value_24)
                                                    _stmt_stack[-1].append(value_25)
                                                    value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_26)
                                                    value_27 = _Cell(value_26)
                                                    _stmt_stack[-1].append(value_27)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_28 = local_t2p_l2867_8f9bdcf0d5_5.get()
                                                            _stmt_stack[-1].append(value_28)
                                                            value_29 = _Cell(value_28)
                                                            _stmt_stack[-1].append(value_29)
                                                            value_30 = _Cell("value")
                                                            _stmt_stack[-1].append(value_30)
                                                            value_31 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_29, value_30)
                                                            _stmt_stack[-1].append(value_31)
                                                            value_32 = _Cell(value_31)
                                                            _stmt_stack[-1].append(value_32)
                                                            value_33 = _roots.keep(_Vector([value_32], 1))
                                                            local_t2p_l2871_691a6d4acb_33 = _roots.bind(_Cell(value_33))
                                                        value_35 = _roots.keep(local_t2p_l2871_691a6d4acb_33)
                                                        value_36 = value_35
                                                    value_37 = _Cell(value_36)
                                                    _stmt_stack[-1].append(value_37)
                                                    value_38 = _Cell("BigInt")
                                                    _stmt_stack[-1].append(value_38)
                                                    value_39 = _Cell(True)
                                                    _stmt_stack[-1].append(value_39)
                                                    value_40 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_25, value_27, value_37, value_38, value_39)
                                                    _stmt_stack[-1].append(value_40)
                                                    local_t2p_l2872_70ca752c9f_40 = value_40
                                                    _roots.scopes[-1].append(local_t2p_l2872_70ca752c9f_40)
                                                _stmt_stack.append([])
                                                try:
                                                    value_42 = local_t2p_l2869_ddd0305f97_16.get()
                                                    _stmt_stack[-1].append(value_42)
                                                    value_43 = _Cell(value_42)
                                                    _stmt_stack[-1].append(value_43)
                                                    value_44 = local_t2p_l2870_2aee5315ee_19.get()
                                                    _stmt_stack[-1].append(value_44)
                                                    value_45 = _Cell(value_44)
                                                    _stmt_stack[-1].append(value_45)
                                                    value_46 = local_t2p_l2872_70ca752c9f_40
                                                    value_47 = _Cell(value_46)
                                                    _stmt_stack[-1].append(value_47)
                                                    value_48 = _Cell(True)
                                                    _stmt_stack[-1].append(value_48)
                                                    value_49 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_43, value_45, value_47, value_48)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_50 = local_t2p_l2872_70ca752c9f_40
                                                value_51 = value_50
                                            return value_51
                                        value_52 = _roots.keep(value_21())
                                        value_53 = value_52
                            except _Thrown as value_15:
                                if value_15.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l2873_c16f6eaadb_53 = _roots.bind(_Cell(value_15.value))
                                else:
                                    raise
                        except BaseException as value_15:
                            value_14 = value_15
                        if not isinstance(value_14, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_14):
                                    pass
                            except BaseException as value_15:
                                value_14 = value_15
                        if value_14 is not None:
                            raise value_14
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_55 = local_t2p_l2867_8f9bdcf0d5_5.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("value")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_59)
                value_61 = value_60
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = "bigint"
                value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                _stmt_stack[-1].append(value_65)
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_63, value_66)
                value_68 = value_67
                value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_68,))
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    _stmt_stack.append([])
                    try:
                        value_72 = local_t2p_l2867_8f9bdcf0d5_5.get()
                        _stmt_stack[-1].append(value_72)
                        raise _Return(value_72)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_73 = local_t2p_l2867_8f9bdcf0d5_5.get()
                        _stmt_stack[-1].append(value_73)
                        value_74 = _Cell(value_73)
                        _stmt_stack[-1].append(value_74)
                        value_75 = _Cell("issues")
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_74, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l2874_8fdb0a19c9_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l2874_8fdb0a19c9_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_78 = local_t2p_l2874_8fdb0a19c9_76
                        value_79 = _Cell(value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = "push"
                        value_81 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_80,))
                        _stmt_stack[-1].append(value_81)
                        value_82 = _Cell(value_81)
                        _stmt_stack[-1].append(value_82)
                        value_83 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_79, value_82)
                        _stmt_stack[-1].append(value_83)
                        local_t2p_l2875_fa6bfcd261_83 = value_83
                        _roots.scopes[-1].append(local_t2p_l2875_fa6bfcd261_83)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_85 = local_t2p_l2874_8fdb0a19c9_76
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = local_t2p_l2875_fa6bfcd261_83
                        value_88 = _Cell(value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_86, value_88)
                        _stmt_stack[-1].append(value_89)
                        local_t2p_l2876_52add3e195_89 = value_89
                        _roots.scopes[-1].append(local_t2p_l2876_52add3e195_89)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_91 = local_t2p_l2876_52add3e195_89
                    value_92 = _Cell(value_91)
                    _stmt_stack[-1].append(value_92)
                    value_93 = local_t2p_l2874_8fdb0a19c9_76
                    value_94 = _Cell(value_93)
                    _stmt_stack[-1].append(value_94)
                    value_95 = local_t2p_l2875_fa6bfcd261_83
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_97 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                    _stmt_stack[-1].append(value_97)
                                    local_t2p_l2877_b1b7ff14a7_97 = value_97
                                    _roots.scopes[-1].append(local_t2p_l2877_b1b7ff14a7_97)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_99 = local_t2p_l2877_b1b7ff14a7_97
                                    value_100 = _Cell(value_99)
                                    _stmt_stack[-1].append(value_100)
                                    value_101 = _Cell("expected")
                                    _stmt_stack[-1].append(value_101)
                                    value_102 = "bigint"
                                    value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_102,))
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = _Cell(value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_100, value_101, value_104)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_106 = local_t2p_l2877_b1b7ff14a7_97
                                    value_107 = _Cell(value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell("code")
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = "invalid_type"
                                    value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                                    _stmt_stack[-1].append(value_110)
                                    value_111 = _Cell(value_110)
                                    _stmt_stack[-1].append(value_111)
                                    value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_107, value_108, value_111)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_113 = local_t2p_l2877_b1b7ff14a7_97
                                    value_114 = _Cell(value_113)
                                    _stmt_stack[-1].append(value_114)
                                    value_115 = _Cell("input")
                                    _stmt_stack[-1].append(value_115)
                                    value_116 = local_t2p_l2867_8f9bdcf0d5_5.get()
                                    _stmt_stack[-1].append(value_116)
                                    value_117 = _Cell(value_116)
                                    _stmt_stack[-1].append(value_117)
                                    value_118 = _Cell("value")
                                    _stmt_stack[-1].append(value_118)
                                    value_119 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_117, value_118)
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_114, value_115, value_120)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_122 = local_t2p_l2877_b1b7ff14a7_97
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    value_124 = _Cell("inst")
                                    _stmt_stack[-1].append(value_124)
                                    value_125 = local_t2p_l2862_12b3516db0_0.get()
                                    _stmt_stack[-1].append(value_125)
                                    value_126 = _Cell(value_125)
                                    _stmt_stack[-1].append(value_126)
                                    value_127 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_123, value_124, value_126)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_128 = local_t2p_l2877_b1b7ff14a7_97
                                value_129 = value_128
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _roots.keep(_Vector([value_130], 1))
                            local_t2p_l2878_02cfe5e390_131 = _roots.bind(_Cell(value_131))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_133 = _roots.keep(local_t2p_l2878_02cfe5e390_131)
                        value_134 = value_133
                    value_135 = _Cell(value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_92, value_94, value_96, value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = value_136
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_138 = local_t2p_l2867_8f9bdcf0d5_5.get()
                _stmt_stack[-1].append(value_138)
                raise _Return(value_138)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_139)
                raise _Return(value_139)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0775cce286 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0775cce286(state, local_t2p_l2879_a3a324f11c_0, local_t2p_l2880_e3fd7a56c0_1, local_t2p_l2881_34a726802b_2, local_t2p_l2882_d7691964a6_3, local_t2p_l2883_26a18b66a6_4, local_t2p_l2884_5eae0c7da6_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0775cce286"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0775cce286, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0775cce286:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0775cce286 = True
    with state._heap.frame(state, (local_t2p_l2879_a3a324f11c_0, local_t2p_l2880_e3fd7a56c0_1, local_t2p_l2881_34a726802b_2, local_t2p_l2882_d7691964a6_3, local_t2p_l2883_26a18b66a6_4, local_t2p_l2884_5eae0c7da6_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2879_a3a324f11c_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2880_e3fd7a56c0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2884_5eae0c7da6_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2881_34a726802b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2882_d7691964a6_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2884_5eae0c7da6_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2884_5eae0c7da6_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = fn____npm_cache_packages_e149b34141797f1bdf_5b333c4b18(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
                _stmt_stack[-1].append(value_27)
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a = False
def fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a(state, local_t2p_l2938_2c4543433e_0, local_t2p_l2939_cce6236fbd_1, local_t2p_l2940_0287974719_2, local_t2p_l2941_324546b1cc_3, local_t2p_l2942_6945542912_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_91b1926c7a = True
    with state._heap.frame(state, (local_t2p_l2938_2c4543433e_0, local_t2p_l2939_cce6236fbd_1, local_t2p_l2940_0287974719_2, local_t2p_l2941_324546b1cc_3, local_t2p_l2942_6945542912_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l2943_946d118f9d_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l2943_946d118f9d_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l2943_946d118f9d_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2944_180957de17_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2944_180957de17_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l2943_946d118f9d_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l2944_180957de17_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l2945_7700bec1cd_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l2945_7700bec1cd_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l2945_7700bec1cd_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l2943_946d118f9d_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l2944_180957de17_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2941_324546b1cc_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l2942_6945542912_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l2946_4b03be0aed_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l2946_4b03be0aed_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l2941_324546b1cc_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l2947_2304b6e4e7_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l2947_2304b6e4e7_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l2948_3345584bce_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l2948_3345584bce_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(2.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload, _ctx) => {\n        const input = payload.value;\n        if (typeof input === \"symbol\")\n            return payload;\n        payload.issues.push({\n            expected: \"symbol\",\n            code: \"invalid_type\",\n            input,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l2941_324546b1cc_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_e7cd52c72b), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l2949_a4d4249d01_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l2949_a4d4249d01_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l2947_2304b6e4e7_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l2948_3345584bce_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l2949_a4d4249d01_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l2949_a4d4249d01_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_302da58eac = False
def fn____npm_cache_packages_e149b34141797f1bdf_302da58eac(state, local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1, local_t2p_l3102_e6b468c85a_2, local_t2p_l3103_a6426f0e42_3, local_t2p_l3104_9f7f2b62e2_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_302da58eac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_302da58eac, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f22fe843b75e, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_302da58eac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_302da58eac = True
    with state._heap.frame(state, (local_t2p_l3100_8d32b6bfb6_0, local_t2p_l3101_d0e9644744_1, local_t2p_l3102_e6b468c85a_2, local_t2p_l3103_a6426f0e42_3, local_t2p_l3104_9f7f2b62e2_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_6 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell(value_6)
                        _stmt_stack[-1].append(value_7)
                        value_8 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_8)
                        value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_7, value_8)
                        _stmt_stack[-1].append(value_9)
                        local_t2p_l3105_6e629efb99_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l3105_6e629efb99_9)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_11 = local_t2p_l3105_6e629efb99_9
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = "init"
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l3106_0b7e172603_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l3106_0b7e172603_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l3105_6e629efb99_9
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = local_t2p_l3106_0b7e172603_16
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                        _stmt_stack[-1].append(value_22)
                        local_t2p_l3107_3d5b985799_22 = value_22
                        _roots.scopes[-1].append(local_t2p_l3107_3d5b985799_22)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_24 = local_t2p_l3107_3d5b985799_22
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = local_t2p_l3105_6e629efb99_9
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3106_0b7e172603_16
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l3103_a6426f0e42_3.get()
                            value_31 = _Cell(value_30)
                            value_32 = local_t2p_l3104_9f7f2b62e2_4.get()
                            value_33 = _Cell(value_32)
                            value_34 = _Vector([value_31, value_33], 2)
                            local_t2p_l3108_67448000dc_34 = _roots.bind(_Cell(value_34))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_36 = _roots.keep(local_t2p_l3108_67448000dc_34)
                        value_37 = value_36
                    value_38 = _Cell(value_37)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = value_39
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_41 = local_t2p_l3103_a6426f0e42_3.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell("_zod")
                        _stmt_stack[-1].append(value_43)
                        value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                        _stmt_stack[-1].append(value_44)
                        local_t2p_l3109_29bdcc360c_44 = value_44
                        _roots.scopes[-1].append(local_t2p_l3109_29bdcc360c_44)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_46 = "parse"
                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                        local_t2p_l3110_03467bd73a_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l3110_03467bd73a_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = _Cell("")
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(2.0)
                            _stmt_stack[-1].append(value_50)
                            value_51 = _Cell("(payload, _ctx) => {\n        payload.issues.push({\n            expected: \"never\",\n            code: \"invalid_type\",\n            input: payload.value,\n            inst,\n        });\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(False)
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(True)
                            _stmt_stack[-1].append(value_53)
                            value_54 = local_t2p_l3103_a6426f0e42_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            def value_56(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_c997f91e43(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_57 = capture0.get()
                                    value_58 = _storage._copy_e18b50ad06c684(value_57, True)
                                    value_59 = _Cell(value_58)
                                    return value_56(value_59)
                                return _Function(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_c997f91e43, invoke, clone, state._function_code(unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_c997f91e43), (state, capture0,))
                            value_60 = _roots.keep(value_56(value_55))
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_49, value_50, value_51, value_52, value_53, value_61)
                            _stmt_stack[-1].append(value_62)
                            local_t2p_l3111_24f8cf993e_62 = value_62
                            _roots.scopes[-1].append(local_t2p_l3111_24f8cf993e_62)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_64 = local_t2p_l3109_29bdcc360c_44
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l3110_03467bd73a_47
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l3111_24f8cf993e_62
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(True)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_65, value_67, value_69, value_70)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_72 = local_t2p_l3111_24f8cf993e_62
                        value_73 = value_72
                    value_74 = _roots.keep(value_73)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_75)
                return value_75
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e = False
def fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e(state, local_t2p_l3387_ae16cd964f_0, local_t2p_l3388_65cb7297a8_1, local_t2p_l3389_fb5bc52b41_2, local_t2p_l3390_22cc3b2b6c_3, local_t2p_l3391_4244a32e07_4, local_t2p_l3392_6f6c32a0a2_5, local_t2p_l3393_5dce145151_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80a3461e5e = True
    with state._heap.frame(state, (local_t2p_l3387_ae16cd964f_0, local_t2p_l3388_65cb7297a8_1, local_t2p_l3389_fb5bc52b41_2, local_t2p_l3390_22cc3b2b6c_3, local_t2p_l3391_4244a32e07_4, local_t2p_l3392_6f6c32a0a2_5, local_t2p_l3393_5dce145151_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3387_ae16cd964f_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3388_65cb7297a8_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3389_fb5bc52b41_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3393_5dce145151_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3390_22cc3b2b6c_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3391_4244a32e07_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3393_5dce145151_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l3393_5dce145151_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_6ac0b4412e(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399(state, local_t2p_l3523_aace615779_0, local_t2p_l3524_05413d4bbe_1, local_t2p_l3525_593b4fd010_2, local_t2p_l3526_27624fa03f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c0387f399 = True
    with state._heap.frame(state, (local_t2p_l3523_aace615779_0, local_t2p_l3524_05413d4bbe_1, local_t2p_l3525_593b4fd010_2, local_t2p_l3526_27624fa03f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3526_27624fa03f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3523_aace615779_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3524_05413d4bbe_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3526_27624fa03f_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_e4af97bb3b(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079(state, local_t2p_l3700_01e24e11b6_0, local_t2p_l3701_cec40bec24_1, local_t2p_l3702_87766ec3db_2, local_t2p_l3703_e8ba2872d7_3, local_t2p_l3704_39d18b219f_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079, unit_267b7e6535c3
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_a as unit_267b7e6535c3
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0ecb689079 = True
    with state._heap.frame(state, (local_t2p_l3700_01e24e11b6_0, local_t2p_l3701_cec40bec24_1, local_t2p_l3702_87766ec3db_2, local_t2p_l3703_e8ba2872d7_3, local_t2p_l3704_39d18b219f_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3700_01e24e11b6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3704_39d18b219f_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3701_cec40bec24_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3702_87766ec3db_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_267b7e6535c3.fn____npm_cache_packages_e149b34141797f1bdf_8e5b0969d2(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192 = False
def fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192(state, local_t2p_l3827_ad535620fe_0, local_t2p_l3828_e5aa75ccfc_1, local_t2p_l3829_357f39158a_2, local_t2p_l3830_ba5cab9088_3, local_t2p_l3831_30659a8606_4, local_t2p_l3832_6dbea898f8_5, local_t2p_l3833_f8543982f4_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192, unit_6b0841f9b1e1, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_da2ad9f192 = True
    with state._heap.frame(state, (local_t2p_l3827_ad535620fe_0, local_t2p_l3828_e5aa75ccfc_1, local_t2p_l3829_357f39158a_2, local_t2p_l3830_ba5cab9088_3, local_t2p_l3831_30659a8606_4, local_t2p_l3832_6dbea898f8_5, local_t2p_l3833_f8543982f4_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l3827_ad535620fe_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3828_e5aa75ccfc_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3829_357f39158a_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3833_f8543982f4_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3830_ba5cab9088_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3831_30659a8606_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3833_f8543982f4_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_772576733b(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24)
                _stmt_stack[-1].append(value_25)
                _roots.operands[0].append(value_25)
                return value_25
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f = False
def fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f(state, local_t2p_l3972_7f885f5225_0, local_t2p_l3973_1c11759685_1, local_t2p_l3974_feccb46f36_2, local_t2p_l3975_583f97c7e8_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f, unit_c5fed1039dd5, unit_ed7ded5195a6
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f = True
    with state._heap.frame(state, (local_t2p_l3972_7f885f5225_0, local_t2p_l3973_1c11759685_1, local_t2p_l3974_feccb46f36_2, local_t2p_l3975_583f97c7e8_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3975_583f97c7e8_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3972_7f885f5225_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3973_1c11759685_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3975_583f97c7e8_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_8348621594(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c953828289 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c953828289(state, local_t2p_l3976_eb1f63db46_0, local_t2p_l3977_61a4bd5ac0_1, local_t2p_l3978_27a17abb03_2, local_t2p_l3979_09aa3d56b4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c953828289"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c953828289, unit_4d89f1d7a209, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fb61c2c6814e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c953828289:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_7 as unit_fb61c2c6814e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c953828289 = True
    with state._heap.frame(state, (local_t2p_l3976_eb1f63db46_0, local_t2p_l3977_61a4bd5ac0_1, local_t2p_l3978_27a17abb03_2, local_t2p_l3979_09aa3d56b4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3979_09aa3d56b4_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("def")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("options")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        local_t2p_l3980_581f2bddc1_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l3980_581f2bddc1_11)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l3980_581f2bddc1_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "some"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l3981_f7533ad76f_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l3981_f7533ad76f_18)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_20 = local_t2p_l3980_581f2bddc1_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l3981_f7533ad76f_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l3982_61b35f3fc7_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l3982_61b35f3fc7_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l3982_61b35f3fc7_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l3980_581f2bddc1_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l3981_f7533ad76f_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = _Cell("")
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(1.0)
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell("(o) => o._zod.optin === \"defaulted\"")
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(False)
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(True)
                            _stmt_stack[-1].append(value_36)
                            def value_37():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_37()
                                return _Function(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212, invoke, clone, state._function_code(unit_fb61c2c6814e.fn____npm_cache_packages_e149b34141797f1bdf_5b1f6c1212), (state, ))
                            value_38 = _roots.keep(value_37())
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_32, value_33, value_34, value_35, value_36, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _roots.keep(_Vector([value_41], 1))
                            local_t2p_l3983_71d9c1128d_42 = _roots.bind(_Cell(value_42))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_44 = _roots.keep(local_t2p_l3983_71d9c1128d_42)
                        value_45 = value_44
                    value_46 = _Cell(value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = value_47
                value_49 = _Cell(value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_49)
                if value_50:
                    value_52 = "defaulted"
                    value_53 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_52,))
                    _stmt_stack[-1].append(value_53)
                    value_51 = value_53
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_54 = local_t2p_l3979_09aa3d56b4_3.get()
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = _Cell("def")
                            _stmt_stack[-1].append(value_56)
                            value_57 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_55, value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = _Cell(value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell("options")
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                            _stmt_stack[-1].append(value_60)
                            local_t2p_l3984_40f0d3ff2a_60 = value_60
                            _roots.scopes[-1].append(local_t2p_l3984_40f0d3ff2a_60)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_62 = local_t2p_l3984_40f0d3ff2a_60
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = "some"
                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                            _stmt_stack[-1].append(value_67)
                            local_t2p_l3985_939d089c10_67 = value_67
                            _roots.scopes[-1].append(local_t2p_l3985_939d089c10_67)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_69 = local_t2p_l3984_40f0d3ff2a_60
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l3985_939d089c10_67
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                            _stmt_stack[-1].append(value_73)
                            local_t2p_l3986_4c2f0f7598_73 = value_73
                            _roots.scopes[-1].append(local_t2p_l3986_4c2f0f7598_73)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = local_t2p_l3986_4c2f0f7598_73
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = local_t2p_l3984_40f0d3ff2a_60
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = local_t2p_l3985_939d089c10_67
                        value_80 = _Cell(value_79)
                        _stmt_stack[-1].append(value_80)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_81 = _Cell("")
                                _stmt_stack[-1].append(value_81)
                                value_82 = _Cell(1.0)
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell("(o) => o._zod.optin !== undefined")
                                _stmt_stack[-1].append(value_83)
                                value_84 = _Cell(False)
                                _stmt_stack[-1].append(value_84)
                                value_85 = _Cell(True)
                                _stmt_stack[-1].append(value_85)
                                def value_86():
                                    def invoke(argument0, argument1, argument2, argument3):
                                        return fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                    def clone():
                                        return value_86()
                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_65a9f7771f), (state, ))
                                value_87 = _roots.keep(value_86())
                                value_88 = _Cell(value_87)
                                _stmt_stack[-1].append(value_88)
                                value_89 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_81, value_82, value_83, value_84, value_85, value_88)
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = _roots.keep(_Vector([value_90], 1))
                                local_t2p_l3987_2b3ccfb867_91 = _roots.bind(_Cell(value_91))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_93 = _roots.keep(local_t2p_l3987_2b3ccfb867_91)
                            value_94 = value_93
                        value_95 = _Cell(value_94)
                        _stmt_stack[-1].append(value_95)
                        value_96 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_95)
                        _stmt_stack[-1].append(value_96)
                        value_97 = value_96
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_98)
                    if value_99:
                        value_101 = "optional"
                        value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                        _stmt_stack[-1].append(value_102)
                        value_100 = value_102
                    else:
                        value_103 = _Cell("undefined")
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell(True)
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        value_100 = value_105
                    value_51 = value_100
                _roots.operands[0].append(value_51)
                return value_51
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313 = False
def fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313(state, local_t2p_l4073_a82ea8eb1b_0, local_t2p_l4074_2aca6689d0_1, local_t2p_l4075_9be48961d8_2, local_t2p_l4076_f7066646a1_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ada78d0313 = True
    with state._heap.frame(state, (local_t2p_l4073_a82ea8eb1b_0, local_t2p_l4074_2aca6689d0_1, local_t2p_l4075_9be48961d8_2, local_t2p_l4076_f7066646a1_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l4076_f7066646a1_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l4073_a82ea8eb1b_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4074_2aca6689d0_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4076_f7066646a1_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_f62b381b1a(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3(state, local_t2p_l4432_10368c9de9_0, local_t2p_l4433_ab836dc5f3_1, local_t2p_l4434_e45882e09f_2, local_t2p_l4435_23616e3d0c_3, local_t2p_l4436_45edef5c5b_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3, unit_6b0841f9b1e1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_1 as unit_6b0841f9b1e1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f96c579fe3 = True
    with state._heap.frame(state, (local_t2p_l4432_10368c9de9_0, local_t2p_l4433_ab836dc5f3_1, local_t2p_l4434_e45882e09f_2, local_t2p_l4435_23616e3d0c_3, local_t2p_l4436_45edef5c5b_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l4432_10368c9de9_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l4436_45edef5c5b_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l4433_ab836dc5f3_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l4434_e45882e09f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_6b0841f9b1e1.fn____npm_cache_packages_e149b34141797f1bdf_7a65126036(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe = False
def fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe(state, local_t2p_l4755_7aa3432e4d_0, local_t2p_l4756_fbf159bf75_1, local_t2p_l4757_3b8aab83e2_2, local_t2p_l4758_06e522fa6f_3, local_t2p_l4759_5b1593738d_4, local_t2p_l4760_d9c094409b_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0542ab48fe = True
    with state._heap.frame(state, (local_t2p_l4755_7aa3432e4d_0, local_t2p_l4756_fbf159bf75_1, local_t2p_l4757_3b8aab83e2_2, local_t2p_l4758_06e522fa6f_3, local_t2p_l4759_5b1593738d_4, local_t2p_l4760_d9c094409b_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l4755_7aa3432e4d_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l4756_fbf159bf75_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l4760_d9c094409b_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l4757_3b8aab83e2_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l4758_06e522fa6f_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l4760_d9c094409b_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_9a59c70e44(state, value_8, value_10, value_12, value_14, value_16, value_21)
                _stmt_stack[-1].append(value_22)
                _roots.operands[0].append(value_22)
                return value_22
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3(state, local_t2p_l5043_ee0e7f8d26_0, local_t2p_l5044_bbc23d999e_1, local_t2p_l5045_074f275d3f_2, local_t2p_l5046_022bff1df2_3, local_t2p_l5047_9d5dd1035d_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3, unit_2128f912f635
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_628f6faaf3 = True
    with state._heap.frame(state, (local_t2p_l5043_ee0e7f8d26_0, local_t2p_l5044_bbc23d999e_1, local_t2p_l5045_074f275d3f_2, local_t2p_l5046_022bff1df2_3, local_t2p_l5047_9d5dd1035d_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5043_ee0e7f8d26_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5047_9d5dd1035d_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5044_bbc23d999e_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5045_074f275d3f_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_ce2ede3686(state, value_7, value_9, value_11, value_13)
                _stmt_stack[-1].append(value_14)
                _roots.operands[0].append(value_14)
                return value_14
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958 = False
def fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958(state, local_t2p_l5326_1934c956be_0, local_t2p_l5327_4d1ae57109_1, local_t2p_l5328_e586eb5758_2, local_t2p_l5329_47af0fc7df_3, local_t2p_l5330_0ea2cd5bfd_4, local_t2p_l5331_015244dc99_5, local_t2p_l5332_9e82840412_6, local_t2p_l5333_768fa0fcb4_7, local_t2p_l5334_4fda45fcc7_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958, unit_af5bb352bec5, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_6 as unit_af5bb352bec5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_a7f29b5958 = True
    with state._heap.frame(state, (local_t2p_l5326_1934c956be_0, local_t2p_l5327_4d1ae57109_1, local_t2p_l5328_e586eb5758_2, local_t2p_l5329_47af0fc7df_3, local_t2p_l5330_0ea2cd5bfd_4, local_t2p_l5331_015244dc99_5, local_t2p_l5332_9e82840412_6, local_t2p_l5333_768fa0fcb4_7, local_t2p_l5334_4fda45fcc7_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l5326_1934c956be_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5327_4d1ae57109_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5328_e586eb5758_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5329_47af0fc7df_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5330_0ea2cd5bfd_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5334_4fda45fcc7_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l5331_015244dc99_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l5332_9e82840412_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l5334_4fda45fcc7_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_af5bb352bec5.fn____npm_cache_packages_e149b34141797f1bdf_5b7002b6eb(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
                _stmt_stack[-1].append(value_31)
                _roots.operands[0].append(value_31)
                return value_31
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

def fn____npm_cache_packages_e149b34141797f1bdf_e6840c0739(state, local_t2p_l5511_7de0cb37c3_0, local_t2p_l5512_d9d6f4abb3_1, local_t2p_l5513_ddb7597f84_2, local_t2p_l5514_97b2243bbc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6840c0739"
    with state._heap.lock:
        _leaf_result = None
        try:
            value_5 = local_t2p_l5511_7de0cb37c3_0.get()
            _leaf_result = value_5
            return _leaf_result
        finally:
            state._heap.poll((state, local_t2p_l5511_7de0cb37c3_0, local_t2p_l5512_d9d6f4abb3_1, local_t2p_l5513_ddb7597f84_2, local_t2p_l5514_97b2243bbc_3, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477(state, local_t2p_l5590_1a5ade4913_0, local_t2p_l5591_989df44e7d_1, local_t2p_l5592_d89a2c19d2_2, local_t2p_l5593_c4b28216b8_3, local_t2p_l5594_f2d5789396_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477, unit_05c5b9600a1d, unit_2128f912f635, unit_232313f05355, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477:
        from pcc_npm_zod.units.v4.core import core_16267fbb1d as unit_05c5b9600a1d
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f32a41d477 = True
    with state._heap.frame(state, (local_t2p_l5590_1a5ade4913_0, local_t2p_l5591_989df44e7d_1, local_t2p_l5592_d89a2c19d2_2, local_t2p_l5593_c4b28216b8_3, local_t2p_l5594_f2d5789396_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("memo")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l5595_153c416f96_8 = value_8
                _roots.scopes[-1].append(local_t2p_l5595_153c416f96_8)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l5596_271fc8e132_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l5596_271fc8e132_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l5596_271fc8e132_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l5597_5f5ba8e053_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l5597_5f5ba8e053_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l5596_271fc8e132_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l5597_5f5ba8e053_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l5598_e8a01feed8_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l5598_e8a01feed8_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l5598_e8a01feed8_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l5596_271fc8e132_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l5597_5f5ba8e053_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l5593_c4b28216b8_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l5594_f2d5789396_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l5599_52c8b2b5b1_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l5599_52c8b2b5b1_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l5595_153c416f96_8
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = state.global____npm_cache_packages_e149b34141797f1bdf_63a5eda812.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_48)
                _stmt_stack[-1].append(value_49)
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell("globalConfig")
                _stmt_stack[-1].append(value_51)
                value_52 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_50, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = _Cell("memoizer")
                _stmt_stack[-1].append(value_54)
                value_55 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_53, value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_56)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = local_t2p_l5595_153c416f96_8
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l5600_8d77d46f37_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l5600_8d77d46f37_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l5600_8d77d46f37_60
                    value_63 = value_62.tag
                    value_64 = value_63 == 0
                    value_65 = value_64
                    if not value_64:
                        value_66 = local_t2p_l5600_8d77d46f37_60
                        value_67 = value_66.tag
                        value_68 = value_67 == 1
                        value_65 = value_68
                    if value_65:
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_70)
                        value_69 = value_70
                    else:
                        with _roots.heap.scope_context:
                            try:
                                value_71 = local_t2p_l5600_8d77d46f37_60
                                local_t2p_l5601_0a7e93b556_71 = value_71
                                _roots.scopes[-1].append(local_t2p_l5601_0a7e93b556_71)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_73 = local_t2p_l5601_0a7e93b556_71
                                value_74 = _Cell(value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = "attach"
                                value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                                _stmt_stack[-1].append(value_76)
                                value_77 = _Cell(value_76)
                                _stmt_stack[-1].append(value_77)
                                value_78 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_74, value_77)
                                _stmt_stack[-1].append(value_78)
                                local_t2p_l5602_69bafbb84b_78 = value_78
                                _roots.scopes[-1].append(local_t2p_l5602_69bafbb84b_78)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_80 = local_t2p_l5601_0a7e93b556_71
                                value_81 = _Cell(value_80)
                                _stmt_stack[-1].append(value_81)
                                value_82 = local_t2p_l5602_69bafbb84b_78
                                value_83 = _Cell(value_82)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_81, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l5603_f731619a85_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l5603_f731619a85_84)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_86 = local_t2p_l5603_f731619a85_84
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l5601_0a7e93b556_71
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = local_t2p_l5602_69bafbb84b_78
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            with _roots.heap.scope_context:
                                try:
                                    value_92 = local_t2p_l5593_c4b28216b8_3.get()
                                    value_93 = _Cell(value_92)
                                    value_94 = _Vector([value_93], 1)
                                    local_t2p_l5604_c6f9d2153c_94 = _roots.bind(_Cell(value_94))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l5604_c6f9d2153c_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_87, value_89, value_91, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = value_99
                        value_69 = value_100
                    value_101 = _roots.keep(value_69)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l5593_c4b28216b8_3.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = _Cell("_zod")
                        _stmt_stack[-1].append(value_104)
                        value_105 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_103, value_104)
                        _stmt_stack[-1].append(value_105)
                        local_t2p_l5605_b5b9f2ee9f_105 = value_105
                        _roots.scopes[-1].append(local_t2p_l5605_b5b9f2ee9f_105)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_107 = "parse"
                        value_108 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_107,))
                        local_t2p_l5606_b038060257_108 = value_108
                        _roots.scopes[-1].append(local_t2p_l5606_b038060257_108)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_110 = _Cell("")
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(2.0)
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell("(payload, ctx) => {\n        const input = payload.value;\n        if (!(input instanceof Set)) {\n            payload.issues.push({\n                input,\n                inst,\n                expected: \"set\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        const proms = [];\n        payload.value = memo ? memo.alloc(inst, payload, new Set(), ctx) : new Set();\n        const abortEarly = ctx?.abortEarly;\n        let seen = payload.issues.length;\n        for (const item of input) {\n            if (abortEarly && payload.issues.length !== seen) {\n                if (util.aborted(payload, seen))\n                    break;\n                seen = payload.issues.length;\n            }\n            const result = def.valueType._zod.run({ value: item, issues: [] }, ctx);\n            if (result instanceof Promise) {\n                proms.push(result.then((result) => handleSetResult(result, payload)));\n            }\n            else\n                handleSetResult(result, payload);\n        }\n        if (proms.length)\n            return Promise.all(proms).then(() => payload);\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(False)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(True)
                            _stmt_stack[-1].append(value_114)
                            value_115 = local_t2p_l5593_c4b28216b8_3.get()
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l5594_f2d5789396_4.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = local_t2p_l5595_153c416f96_8
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            def value_121(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_122 = capture0.get()
                                    value_123 = _storage._copy_e18b50ad06c684(value_122, True)
                                    value_124 = _Cell(value_123)
                                    value_125 = capture1.get()
                                    value_126 = _storage._copy_e18b50ad06c684(value_125, True)
                                    value_127 = _Cell(value_126)
                                    value_128 = capture2.get()
                                    value_129 = _Cell(value_128)
                                    return value_121(value_124, value_127, value_129)
                                return _Function(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4, invoke, clone, state._function_code(unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_96349c13d4), (state, capture0, capture1, capture2,))
                            value_130 = _roots.keep(value_121(value_116, value_118, value_120))
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_110, value_111, value_112, value_113, value_114, value_131)
                            _stmt_stack[-1].append(value_132)
                            local_t2p_l5607_d7b0874072_132 = value_132
                            _roots.scopes[-1].append(local_t2p_l5607_d7b0874072_132)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_134 = local_t2p_l5605_b5b9f2ee9f_105
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = local_t2p_l5606_b038060257_108
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = local_t2p_l5607_d7b0874072_132
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(True)
                            _stmt_stack[-1].append(value_140)
                            value_141 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_135, value_137, value_139, value_140)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_142 = local_t2p_l5607_d7b0874072_132
                        value_143 = value_142
                    value_144 = _roots.keep(value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:30563")
                _stmt_stack[-1].append(value_145)
                value_146 = _Cell("capSize")
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(2.0)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell("function capSize(inst, size) {\n    const caps = util.sizeCaps(inst._zod.def.checks);\n    if (!caps.length)\n        return;\n    const cap = Math.min(...caps.map((c) => c[0]));\n    const parse = inst._zod.parse;\n    inst._zod.parse = (payload, ctx) => {\n        const n = size(payload.value);\n        if (n > cap && !ctx?.skipChecks && ctx?.direction !== \"backward\") {\n            for (const [max, ch] of util.sizeCaps(inst._zod.def.checks)) {\n                if (n > max && ch._zod.def.when(payload)) {\n                    const start = payload.issues.length;\n                    ch._zod.check(payload);\n                    // the value is still the raw input, so no later check may read it\n                    payload.issues[start].continue = false;\n                    util.attachSchema(payload.issues, start, inst);\n                    return payload;\n                }\n            }\n        }\n        return parse(payload, ctx);\n    };\n}")
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(True)
                _stmt_stack[-1].append(value_149)
                value_150 = _Cell(True)
                _stmt_stack[-1].append(value_150)
                def value_151():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_151()
                    return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_33d91985a2), (state, ))
                value_152 = _roots.keep(value_151())
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_145, value_146, value_147, value_148, value_149, value_150, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_156)
                value_157 = _Cell(value_156)
                _stmt_stack[-1].append(value_157)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l5593_c4b28216b8_3.get()
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = state.global____npm_cache_packages_e149b34141797f1bdf_1cd22a9b5a.get()
                        _stmt_stack[-1].append(value_160)
                        value_161 = _Cell(value_160)
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell("setSize")
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_161, value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = _Cell(value_163)
                        _stmt_stack[-1].append(value_164)
                        value_165 = _roots.keep(_Vector([value_159, value_164], 2))
                        local_t2p_l5608_d1fc79620a_165 = _roots.bind(_Cell(value_165))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_167 = _roots.keep(local_t2p_l5608_d1fc79620a_165)
                    value_168 = value_167
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("capSize")
                _stmt_stack[-1].append(value_170)
                value_171 = _Cell(True)
                _stmt_stack[-1].append(value_171)
                value_172 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_155, value_157, value_169, value_170, value_171)
                _stmt_stack[-1].append(value_172)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_173)
                return value_173
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da = False
def fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da(state, local_t2p_l5685_b4f7a9c9e9_0, local_t2p_l5686_2766533595_1, local_t2p_l5687_fbe5ea67c2_2, local_t2p_l5688_6015d4ddaa_3, local_t2p_l5689_32cc9d5671_4, local_t2p_l5690_33e043f9d8_5, local_t2p_l5691_8c6dc19734_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da, unit_31bab27ef392, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_db6fb5d6da = True
    with state._heap.frame(state, (local_t2p_l5685_b4f7a9c9e9_0, local_t2p_l5686_2766533595_1, local_t2p_l5687_fbe5ea67c2_2, local_t2p_l5688_6015d4ddaa_3, local_t2p_l5689_32cc9d5671_4, local_t2p_l5690_33e043f9d8_5, local_t2p_l5691_8c6dc19734_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = local_t2p_l5685_b4f7a9c9e9_0.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5686_2766533595_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5687_fbe5ea67c2_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5691_8c6dc19734_6.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l5688_6015d4ddaa_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l5689_32cc9d5671_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l5691_8c6dc19734_6.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(0.0)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_21, value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = local_t2p_l5691_8c6dc19734_6.get()
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(1.0)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_26, value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_868ceced87(state, value_9, value_11, value_13, value_15, value_17, value_19, value_24, value_29)
                _stmt_stack[-1].append(value_30)
                _roots.operands[0].append(value_30)
                return value_30
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758(state, local_t2p_l5823_b658080f79_0, local_t2p_l5824_36b44df07d_1, local_t2p_l5825_46fb9f0040_2, local_t2p_l5826_6f1f34fad7_3, local_t2p_l5827_4b78e9688a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758, unit_c5fed1039dd5, unit_d2a563a02b60
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_9 as unit_d2a563a02b60
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f4ea249758 = True
    with state._heap.frame(state, (local_t2p_l5823_b658080f79_0, local_t2p_l5824_36b44df07d_1, local_t2p_l5825_46fb9f0040_2, local_t2p_l5826_6f1f34fad7_3, local_t2p_l5827_4b78e9688a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l5823_b658080f79_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l5827_4b78e9688a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l5824_36b44df07d_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l5825_46fb9f0040_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l5827_4b78e9688a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l5827_4b78e9688a_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(1.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_d2a563a02b60.fn____npm_cache_packages_e149b34141797f1bdf_933f1e96c0(state, value_7, value_9, value_11, value_13, value_18, value_23)
                _stmt_stack[-1].append(value_24)
                _roots.operands[0].append(value_24)
                return value_24
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5(state, local_t2p_l5913_4580442697_0, local_t2p_l5914_ee19b846a3_1, local_t2p_l5915_525e8a1b77_2, local_t2p_l5916_0972da2804_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9605c282e5 = True
    with state._heap.frame(state, (local_t2p_l5913_4580442697_0, local_t2p_l5914_ee19b846a3_1, local_t2p_l5915_525e8a1b77_2, local_t2p_l5916_0972da2804_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l5916_0972da2804_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("optin")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = "defaulted"
                value_20 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_19,))
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_18, value_21)
                value_23 = value_22
                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_23,))
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_25)
                if value_26:
                    value_28 = "defaulted"
                    value_29 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_28,))
                    _stmt_stack[-1].append(value_29)
                    value_27 = value_29
                else:
                    value_30 = "optional"
                    value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                    _stmt_stack[-1].append(value_31)
                    value_27 = value_31
                _roots.operands[0].append(value_27)
                return value_27
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d = False
def fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d(state, local_t2p_l6161_3c46e9e0bd_0, local_t2p_l6162_6ce971f5af_1, local_t2p_l6163_e1f99dd4f8_2, local_t2p_l6164_8ee3013b0f_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e5bcde502d = True
    with state._heap.frame(state, (local_t2p_l6161_3c46e9e0bd_0, local_t2p_l6162_6ce971f5af_1, local_t2p_l6163_e1f99dd4f8_2, local_t2p_l6164_8ee3013b0f_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6164_8ee3013b0f_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell("innerType")
                _stmt_stack[-1].append(value_10)
                value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("_zod")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell("values")
                _stmt_stack[-1].append(value_16)
                value_17 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                _roots.operands[0].append(value_17)
                return value_17
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3800da049e = False
def fn____npm_cache_packages_e149b34141797f1bdf_3800da049e(state, local_t2p_l6231_b27167efae_0, local_t2p_l6232_634a09f3a9_1, local_t2p_l6233_7ba1ab34af_2, local_t2p_l6234_4d36006db0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3800da049e"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800da049e, unit_c5fed1039dd5, unit_f22fe843b75e
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800da049e:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_f as unit_f22fe843b75e
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3800da049e = True
    with state._heap.frame(state, (local_t2p_l6231_b27167efae_0, local_t2p_l6232_634a09f3a9_1, local_t2p_l6233_7ba1ab34af_2, local_t2p_l6234_4d36006db0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6234_4d36006db0_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6231_b27167efae_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6232_634a09f3a9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6234_4d36006db0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l6234_4d36006db0_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_f22fe843b75e.fn____npm_cache_packages_e149b34141797f1bdf_8e144f9a37(state, value_6, value_8, value_10, value_15, value_20)
                _stmt_stack[-1].append(value_21)
                _roots.operands[0].append(value_21)
                return value_21
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441(state, local_t2p_l6712_9537559940_0, local_t2p_l6713_a973fb581c_1, local_t2p_l6714_a40bc0c374_2, local_t2p_l6715_632d87a775_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441, unit_0cc707b6e6a3, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_3 as unit_0cc707b6e6a3
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0fc4830441 = True
    with state._heap.frame(state, (local_t2p_l6712_9537559940_0, local_t2p_l6713_a973fb581c_1, local_t2p_l6714_a40bc0c374_2, local_t2p_l6715_632d87a775_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6715_632d87a775_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6712_9537559940_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6713_a973fb581c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6715_632d87a775_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_0cc707b6e6a3.fn____npm_cache_packages_e149b34141797f1bdf_f2c72e4d5b(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd = False
def fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd(state, local_t2p_l6728_f453f63465_0, local_t2p_l6729_6d2187235c_1, local_t2p_l6730_a396e41544_2, local_t2p_l6731_e039867fe4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd, unit_31a6101285ef, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_e as unit_31a6101285ef
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_88a78019bd = True
    with state._heap.frame(state, (local_t2p_l6728_f453f63465_0, local_t2p_l6729_6d2187235c_1, local_t2p_l6730_a396e41544_2, local_t2p_l6731_e039867fe4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l6731_e039867fe4_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l6728_f453f63465_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l6729_6d2187235c_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l6731_e039867fe4_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_31a6101285ef.fn____npm_cache_packages_e149b34141797f1bdf_dfb9c479c0(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_47c9783854 = False
def fn____npm_cache_packages_e149b34141797f1bdf_47c9783854(state, local_t2p_l7043_cacfdb2bf4_0, local_t2p_l7044_e791bc36b0_1, local_t2p_l7045_a9f98369d0_2, local_t2p_l7046_4b139a2684_3, local_t2p_l7047_8ba71cdec0_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_47c9783854"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c9783854, unit_232313f05355, unit_27fa1200fdb8, unit_31bab27ef392, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_73e301235121, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_cf4162918c00, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_ed7ded5195a6, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c9783854:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_d as unit_31bab27ef392
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_7 as unit_73e301235121
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_4 as unit_ed7ded5195a6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_47c9783854 = True
    with state._heap.frame(state, (local_t2p_l7043_cacfdb2bf4_0, local_t2p_l7044_e791bc36b0_1, local_t2p_l7045_a9f98369d0_2, local_t2p_l7046_4b139a2684_3, local_t2p_l7047_8ba71cdec0_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("regexParts")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l7048_9bab9c9c06_8 = _roots.bind(_Cell(value_8))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_10 = state.global____npm_cache_packages_e149b34141797f1bdf_89a613e8f2.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("$ZodType")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l7049_bff6c5006b_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l7049_bff6c5006b_13)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l7049_bff6c5006b_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "init"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l7050_79eac2393e_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l7050_79eac2393e_20)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_22 = local_t2p_l7049_bff6c5006b_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l7050_79eac2393e_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l7051_ac913e4996_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l7051_ac913e4996_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l7051_ac913e4996_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l7049_bff6c5006b_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l7050_79eac2393e_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = local_t2p_l7046_4b139a2684_3.get()
                            value_35 = _Cell(value_34)
                            value_36 = local_t2p_l7047_8ba71cdec0_4.get()
                            value_37 = _Cell(value_36)
                            value_38 = _Vector([value_35, value_37], 2)
                            local_t2p_l7052_1e66c7969d_38 = _roots.bind(_Cell(value_38))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_40 = _roots.keep(local_t2p_l7052_1e66c7969d_38)
                        value_41 = value_40
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_42)
                    _stmt_stack[-1].append(value_43)
                    value_44 = value_43
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_45 = local_t2p_l7048_9bab9c9c06_8.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                with _roots.heap.scope_context:
                    try:
                        value_47 = _Vector([], 0)
                        local_t2p_l7053_a817eb1f71_47 = _roots.bind(_Cell(value_47))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_49 = _roots.keep(local_t2p_l7053_a817eb1f71_47)
                    value_50 = value_49
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell(value_52)
                _stmt_stack[-1].append(value_53)
                value_54 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_46, value_53)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l7047_8ba71cdec0_4.get()
                        _stmt_stack[-1].append(value_55)
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = _Cell("parts")
                        _stmt_stack[-1].append(value_57)
                        value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l7054_3cbc23e2ff_60 = _roots.bind(_Cell(value_60))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l7054_3cbc23e2ff_60.get()
                        _stmt_stack[-1].append(value_62)
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = _Cell(0.0)
                        _stmt_stack[-1].append(value_64)
                        value_65 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_63, value_64)
                        local_t2p_l7055_ce7645f2fb_65 = value_65
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_67 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_69 = local_t2p_l7055_ce7645f2fb_65
                                            value_70 = value_69 >= 0.0
                                            value_71 = value_70
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_71:
                                            break
                                        try:
                                            def value_72():
                                                nonlocal local_t2p_l7055_ce7645f2fb_65
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_73 = local_t2p_l7054_3cbc23e2ff_60.get()
                                                        _stmt_stack[-1].append(value_73)
                                                        value_74 = _Cell(value_73)
                                                        _stmt_stack[-1].append(value_74)
                                                        value_75 = local_t2p_l7055_ce7645f2fb_65
                                                        value_76 = _Cell(value_75)
                                                        _stmt_stack[-1].append(value_76)
                                                        value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_74, value_76)
                                                        _stmt_stack[-1].append(value_77)
                                                        local_t2p_l7056_378321b0b5_77 = _roots.bind(_Cell(value_77))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_79 = local_t2p_l7056_378321b0b5_77.get()
                                                                _stmt_stack[-1].append(value_79)
                                                                value_80 = _Cell(value_79)
                                                                _stmt_stack[-1].append(value_80)
                                                                value_81 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_80)
                                                                value_82 = value_81
                                                                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_82,))
                                                                _stmt_stack[-1].append(value_83)
                                                                value_84 = _Cell(value_83)
                                                                _stmt_stack[-1].append(value_84)
                                                                value_85 = "object"
                                                                value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                                                _stmt_stack[-1].append(value_86)
                                                                value_87 = _Cell(value_86)
                                                                _stmt_stack[-1].append(value_87)
                                                                value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_84, value_87)
                                                                value_89 = value_88
                                                                value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                                                                _stmt_stack[-1].append(value_90)
                                                                local_t2p_l7057_52460ac236_90 = value_90
                                                                _roots.scopes[-1].append(local_t2p_l7057_52460ac236_90)
                                                            value_92 = local_t2p_l7057_52460ac236_90
                                                            value_93 = _Cell(value_92)
                                                            _stmt_stack[-1].append(value_93)
                                                            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_93)
                                                            if value_94:
                                                                value_96 = local_t2p_l7056_378321b0b5_77.get()
                                                                _stmt_stack[-1].append(value_96)
                                                                value_97 = _Cell(value_96)
                                                                _stmt_stack[-1].append(value_97)
                                                                value_98 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                _stmt_stack[-1].append(value_98)
                                                                value_99 = _Cell(value_98)
                                                                _stmt_stack[-1].append(value_99)
                                                                value_100 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_97, value_99)
                                                                value_101 = not (value_100)
                                                                value_102 = value_101
                                                                value_103 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_102,))
                                                                _stmt_stack[-1].append(value_103)
                                                                value_95 = value_103
                                                            else:
                                                                value_104 = local_t2p_l7057_52460ac236_90
                                                                value_95 = value_104
                                                            value_105 = _roots.keep(value_95)
                                                        value_106 = _Cell(value_105)
                                                        _stmt_stack[-1].append(value_106)
                                                        value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                                                        if value_107:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_108 = _Cell("source")
                                                                    _stmt_stack[-1].append(value_108)
                                                                    value_109 = _Cell(False)
                                                                    _stmt_stack[-1].append(value_109)
                                                                    value_110 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_108, value_109)
                                                                    _stmt_stack[-1].append(value_110)
                                                                    local_t2p_l7058_084a31372a_110 = value_110
                                                                    _roots.scopes[-1].append(local_t2p_l7058_084a31372a_110)
                                                                with _roots.heap.statement_context:
                                                                    value_112 = local_t2p_l7058_084a31372a_110
                                                                    value_113 = _Cell(value_112)
                                                                    _stmt_stack[-1].append(value_113)
                                                                    value_114 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:99414")
                                                                    _stmt_stack[-1].append(value_114)
                                                                    value_115 = _Cell("partPattern")
                                                                    _stmt_stack[-1].append(value_115)
                                                                    value_116 = _Cell(1.0)
                                                                    _stmt_stack[-1].append(value_116)
                                                                    value_117 = _Cell("function partPattern(schema) {\n    const def = schema._zod.def;\n    const own = schema._zod.pattern?.source;\n    // lazy resolves its inner on the internals, not the def\n    const inner = def.innerType ?? schema._zod.innerType;\n    if (inner) {\n        const before = inner._zod.pattern?.source;\n        const after = partPattern(inner);\n        if (own && before && after && after !== before) {\n            return own.replace(util.cleanRegex(before), () => util.cleanRegex(after));\n        }\n        return own;\n    }\n    if (def.options) {\n        const sources = def.options.map(partPattern);\n        if (sources.every(Boolean))\n            return `^(${sources.map((s) => util.cleanRegex(s)).join(\"|\")})$`;\n    }\n    return leafPattern(schema);\n}")
                                                                    _stmt_stack[-1].append(value_117)
                                                                    value_118 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_118)
                                                                    value_119 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_119)
                                                                    def value_120():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_120()
                                                                        return _Function(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255, invoke, clone, state._function_code(unit_ed7ded5195a6.fn____npm_cache_packages_e149b34141797f1bdf_1ad3132255), (state, ))
                                                                    value_121 = _roots.keep(value_120())
                                                                    value_122 = _Cell(value_121)
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_114, value_115, value_116, value_117, value_118, value_119, value_122)
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell(value_123)
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = _Cell(value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    with _roots.heap.scope_context:
                                                                        try:
                                                                            value_127 = local_t2p_l7056_378321b0b5_77.get()
                                                                            value_128 = _Cell(value_127)
                                                                            value_129 = _Vector([value_128], 1)
                                                                            local_t2p_l7059_9bfca27e89_129 = _roots.bind(_Cell(value_129))
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        value_131 = _roots.keep(local_t2p_l7059_9bfca27e89_129)
                                                                        value_132 = value_131
                                                                    value_133 = _Cell(value_132)
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = _Cell("partPattern")
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_124, value_126, value_133, value_134, value_135)
                                                                    _stmt_stack[-1].append(value_136)
                                                                    value_137 = _Cell(value_136)
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_113, value_137)
                                                                with _roots.heap.statement_context:
                                                                    value_139 = local_t2p_l7058_084a31372a_110
                                                                    value_140 = _Cell(value_139)
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = _Cell(value_141)
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_142)
                                                                    value_144 = not (value_143)
                                                                    value_145 = value_144
                                                                    value_146 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_145,))
                                                                    _stmt_stack[-1].append(value_146)
                                                                    value_147 = _Cell(value_146)
                                                                    _stmt_stack[-1].append(value_147)
                                                                    value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                                                                    if value_148:
                                                                        with _roots.heap.statement_context:
                                                                            value_149 = _Cell("Error")
                                                                            _stmt_stack[-1].append(value_149)
                                                                            value_150 = _Cell(True)
                                                                            _stmt_stack[-1].append(value_150)
                                                                            value_151 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_149, value_150)
                                                                            _stmt_stack[-1].append(value_151)
                                                                            value_152 = _Cell(value_151)
                                                                            _stmt_stack[-1].append(value_152)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_153 = "Invalid template literal part, no pattern found: "
                                                                                    value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                                                                    _stmt_stack[-1].append(value_154)
                                                                                    value_155 = _Cell(value_154)
                                                                                    _stmt_stack[-1].append(value_155)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            def value_156():
                                                                                                nonlocal local_t2p_l7055_ce7645f2fb_65
                                                                                                with _roots.heap.scope_context:
                                                                                                    try:
                                                                                                        value_157 = _Vector([], 0)
                                                                                                        local_t2p_l7060_058051c4f6_157 = _roots.bind(_Cell(value_157))
                                                                                                    finally:
                                                                                                        if _stmt_heap.tables:
                                                                                                            _stmt_heap.work += 1
                                                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                _stmt_heap.collect()
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_159 = _roots.keep(local_t2p_l7060_058051c4f6_157)
                                                                                                        value_160 = _Cell(value_159)
                                                                                                        _stmt_stack[-1].append(value_160)
                                                                                                        value_161 = local_t2p_l7056_378321b0b5_77.get()
                                                                                                        _stmt_stack[-1].append(value_161)
                                                                                                        value_162 = _Cell(value_161)
                                                                                                        _stmt_stack[-1].append(value_162)
                                                                                                        value_163 = _Cell("_zod")
                                                                                                        _stmt_stack[-1].append(value_163)
                                                                                                        value_164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_162, value_163)
                                                                                                        _stmt_stack[-1].append(value_164)
                                                                                                        value_165 = _Cell(value_164)
                                                                                                        _stmt_stack[-1].append(value_165)
                                                                                                        value_166 = _Cell("traits")
                                                                                                        _stmt_stack[-1].append(value_166)
                                                                                                        value_167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_165, value_166)
                                                                                                        _stmt_stack[-1].append(value_167)
                                                                                                        value_168 = _Cell(value_167)
                                                                                                        _stmt_stack[-1].append(value_168)
                                                                                                        value_169 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSpreadInto_288579____b1ff4e4db0(state, value_160, value_168)
                                                                                                    value_170 = _roots.keep(local_t2p_l7060_058051c4f6_157)
                                                                                                    value_171 = value_170
                                                                                                return value_171
                                                                                            value_172 = _roots.keep(value_156())
                                                                                            value_173 = _Cell(value_172)
                                                                                            _stmt_stack[-1].append(value_173)
                                                                                            value_174 = unit_73e301235121.fn_t2p_rt_core_ts_jsArrayNew_64458____3abe00c775(state, value_173)
                                                                                            _stmt_stack[-1].append(value_174)
                                                                                            local_t2p_l7061_f5adcade20_174 = value_174
                                                                                            _roots.scopes[-1].append(local_t2p_l7061_f5adcade20_174)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_176 = local_t2p_l7061_f5adcade20_174
                                                                                            value_177 = _Cell(value_176)
                                                                                            _stmt_stack[-1].append(value_177)
                                                                                            value_178 = "shift"
                                                                                            value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                                                                            _stmt_stack[-1].append(value_179)
                                                                                            value_180 = _Cell(value_179)
                                                                                            _stmt_stack[-1].append(value_180)
                                                                                            value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                                                                                            _stmt_stack[-1].append(value_181)
                                                                                            local_t2p_l7062_ccc372905c_181 = value_181
                                                                                            _roots.scopes[-1].append(local_t2p_l7062_ccc372905c_181)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_183 = local_t2p_l7061_f5adcade20_174
                                                                                            value_184 = _Cell(value_183)
                                                                                            _stmt_stack[-1].append(value_184)
                                                                                            value_185 = local_t2p_l7062_ccc372905c_181
                                                                                            value_186 = _Cell(value_185)
                                                                                            _stmt_stack[-1].append(value_186)
                                                                                            value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                                                                                            _stmt_stack[-1].append(value_187)
                                                                                            local_t2p_l7063_dae55d0cef_187 = value_187
                                                                                            _roots.scopes[-1].append(local_t2p_l7063_dae55d0cef_187)
                                                                                        value_189 = local_t2p_l7063_dae55d0cef_187
                                                                                        value_190 = _Cell(value_189)
                                                                                        _stmt_stack[-1].append(value_190)
                                                                                        value_191 = local_t2p_l7061_f5adcade20_174
                                                                                        value_192 = _Cell(value_191)
                                                                                        _stmt_stack[-1].append(value_192)
                                                                                        value_193 = local_t2p_l7062_ccc372905c_181
                                                                                        value_194 = _Cell(value_193)
                                                                                        _stmt_stack[-1].append(value_194)
                                                                                        def value_195():
                                                                                            nonlocal local_t2p_l7055_ce7645f2fb_65
                                                                                            with _roots.heap.scope_context:
                                                                                                try:
                                                                                                    value_196 = _Vector([], 0)
                                                                                                    local_t2p_l7064_1687488e83_196 = _roots.bind(_Cell(value_196))
                                                                                                finally:
                                                                                                    if _stmt_heap.tables:
                                                                                                        _stmt_heap.work += 1
                                                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                            _stmt_heap.collect()
                                                                                                value_198 = _roots.keep(local_t2p_l7064_1687488e83_196)
                                                                                                value_199 = value_198
                                                                                            return value_199
                                                                                        value_200 = _roots.keep(value_195())
                                                                                        value_201 = _Cell(value_200)
                                                                                        _stmt_stack[-1].append(value_201)
                                                                                        value_202 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_201)
                                                                                        _stmt_stack[-1].append(value_202)
                                                                                        value_203 = value_202
                                                                                    value_204 = _Cell(value_203)
                                                                                    _stmt_stack[-1].append(value_204)
                                                                                    value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_204)
                                                                                    _stmt_stack[-1].append(value_205)
                                                                                    value_206 = _Cell(value_205)
                                                                                    _stmt_stack[-1].append(value_206)
                                                                                    value_207 = ""
                                                                                    value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                                                                    _stmt_stack[-1].append(value_208)
                                                                                    value_209 = _Cell(value_208)
                                                                                    _stmt_stack[-1].append(value_209)
                                                                                    value_210 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_206, value_209)
                                                                                    _stmt_stack[-1].append(value_210)
                                                                                    value_211 = _Cell(value_210)
                                                                                    _stmt_stack[-1].append(value_211)
                                                                                    value_212 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_155, value_211)
                                                                                    _stmt_stack[-1].append(value_212)
                                                                                    value_213 = _Cell(value_212)
                                                                                    _stmt_stack[-1].append(value_213)
                                                                                    value_214 = _roots.keep(_Vector([value_213], 1))
                                                                                    local_t2p_l7065_a61fa5cebc_214 = _roots.bind(_Cell(value_214))
                                                                                value_216 = _roots.keep(local_t2p_l7065_a61fa5cebc_214)
                                                                                value_217 = value_216
                                                                            value_218 = _Cell(value_217)
                                                                            _stmt_stack[-1].append(value_218)
                                                                            value_219 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_152, value_218)
                                                                            _stmt_stack[-1].append(value_219)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_219, True)
                                                                    else:
                                                                        pass
                                                                with _roots.heap.statement_context:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_220 = local_t2p_l7048_9bab9c9c06_8.get()
                                                                            _stmt_stack[-1].append(value_220)
                                                                            value_221 = _Cell(value_220)
                                                                            _stmt_stack[-1].append(value_221)
                                                                            value_222 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_221)
                                                                            _stmt_stack[-1].append(value_222)
                                                                            local_t2p_l7066_746385d15e_222 = value_222
                                                                            _roots.scopes[-1].append(local_t2p_l7066_746385d15e_222)
                                                                        with _roots.heap.statement_context:
                                                                            value_224 = local_t2p_l7066_746385d15e_222
                                                                            value_225 = _Cell(value_224)
                                                                            _stmt_stack[-1].append(value_225)
                                                                            value_226 = "push"
                                                                            value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_226,))
                                                                            _stmt_stack[-1].append(value_227)
                                                                            value_228 = _Cell(value_227)
                                                                            _stmt_stack[-1].append(value_228)
                                                                            value_229 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_225, value_228)
                                                                            _stmt_stack[-1].append(value_229)
                                                                            local_t2p_l7067_0048d86a68_229 = value_229
                                                                            _roots.scopes[-1].append(local_t2p_l7067_0048d86a68_229)
                                                                        with _roots.heap.statement_context:
                                                                            value_231 = local_t2p_l7066_746385d15e_222
                                                                            value_232 = _Cell(value_231)
                                                                            _stmt_stack[-1].append(value_232)
                                                                            value_233 = local_t2p_l7067_0048d86a68_229
                                                                            value_234 = _Cell(value_233)
                                                                            _stmt_stack[-1].append(value_234)
                                                                            value_235 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_232, value_234)
                                                                            _stmt_stack[-1].append(value_235)
                                                                            local_t2p_l7068_7e829b7964_235 = value_235
                                                                            _roots.scopes[-1].append(local_t2p_l7068_7e829b7964_235)
                                                                        value_237 = local_t2p_l7068_7e829b7964_235
                                                                        value_238 = _Cell(value_237)
                                                                        _stmt_stack[-1].append(value_238)
                                                                        value_239 = local_t2p_l7066_746385d15e_222
                                                                        value_240 = _Cell(value_239)
                                                                        _stmt_stack[-1].append(value_240)
                                                                        value_241 = local_t2p_l7067_0048d86a68_229
                                                                        value_242 = _Cell(value_241)
                                                                        _stmt_stack[-1].append(value_242)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_243 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                        _stmt_stack[-1].append(value_243)
                                                                                        value_244 = _Cell(value_243)
                                                                                        _stmt_stack[-1].append(value_244)
                                                                                        value_245 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_244)
                                                                                        _stmt_stack[-1].append(value_245)
                                                                                        local_t2p_l7069_2d002f56e8_245 = value_245
                                                                                        _roots.scopes[-1].append(local_t2p_l7069_2d002f56e8_245)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_247 = local_t2p_l7069_2d002f56e8_245
                                                                                        value_248 = _Cell(value_247)
                                                                                        _stmt_stack[-1].append(value_248)
                                                                                        value_249 = "cleanRegex"
                                                                                        value_250 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_249,))
                                                                                        _stmt_stack[-1].append(value_250)
                                                                                        value_251 = _Cell(value_250)
                                                                                        _stmt_stack[-1].append(value_251)
                                                                                        value_252 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_248, value_251)
                                                                                        _stmt_stack[-1].append(value_252)
                                                                                        local_t2p_l7070_7bb1714a7d_252 = value_252
                                                                                        _roots.scopes[-1].append(local_t2p_l7070_7bb1714a7d_252)
                                                                                    with _roots.heap.statement_context:
                                                                                        value_254 = local_t2p_l7069_2d002f56e8_245
                                                                                        value_255 = _Cell(value_254)
                                                                                        _stmt_stack[-1].append(value_255)
                                                                                        value_256 = local_t2p_l7070_7bb1714a7d_252
                                                                                        value_257 = _Cell(value_256)
                                                                                        _stmt_stack[-1].append(value_257)
                                                                                        value_258 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_255, value_257)
                                                                                        _stmt_stack[-1].append(value_258)
                                                                                        local_t2p_l7071_ae2b0fa777_258 = value_258
                                                                                        _roots.scopes[-1].append(local_t2p_l7071_ae2b0fa777_258)
                                                                                    value_260 = local_t2p_l7071_ae2b0fa777_258
                                                                                    value_261 = _Cell(value_260)
                                                                                    _stmt_stack[-1].append(value_261)
                                                                                    value_262 = local_t2p_l7069_2d002f56e8_245
                                                                                    value_263 = _Cell(value_262)
                                                                                    _stmt_stack[-1].append(value_263)
                                                                                    value_264 = local_t2p_l7070_7bb1714a7d_252
                                                                                    value_265 = _Cell(value_264)
                                                                                    _stmt_stack[-1].append(value_265)
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_266 = local_t2p_l7058_084a31372a_110
                                                                                            value_267 = _Cell(value_266)
                                                                                            _stmt_stack[-1].append(value_267)
                                                                                            value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                                                                            _stmt_stack[-1].append(value_268)
                                                                                            value_269 = _Cell(value_268)
                                                                                            _stmt_stack[-1].append(value_269)
                                                                                            value_270 = _roots.keep(_Vector([value_269], 1))
                                                                                            local_t2p_l7072_d52099284f_270 = _roots.bind(_Cell(value_270))
                                                                                        value_272 = _roots.keep(local_t2p_l7072_d52099284f_270)
                                                                                        value_273 = value_272
                                                                                    value_274 = _Cell(value_273)
                                                                                    _stmt_stack[-1].append(value_274)
                                                                                    value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_261, value_263, value_265, value_274)
                                                                                    _stmt_stack[-1].append(value_275)
                                                                                    value_276 = value_275
                                                                                value_277 = _Cell(value_276)
                                                                                _stmt_stack[-1].append(value_277)
                                                                                value_278 = _roots.keep(_Vector([value_277], 1))
                                                                                local_t2p_l7073_77cb380c5c_278 = _roots.bind(_Cell(value_278))
                                                                            value_280 = _roots.keep(local_t2p_l7073_77cb380c5c_278)
                                                                            value_281 = value_280
                                                                        value_282 = _Cell(value_281)
                                                                        _stmt_stack[-1].append(value_282)
                                                                        value_283 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_238, value_240, value_242, value_282)
                                                                        _stmt_stack[-1].append(value_283)
                                                                        value_284 = value_283
                                                        else:
                                                            with _roots.heap.statement_context:
                                                                with _roots.heap.scope_context:
                                                                    with _roots.heap.statement_context:
                                                                        value_285 = local_t2p_l7056_378321b0b5_77.get()
                                                                        _stmt_stack[-1].append(value_285)
                                                                        value_286 = _Cell(value_285)
                                                                        _stmt_stack[-1].append(value_286)
                                                                        value_287 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                                                                        _stmt_stack[-1].append(value_287)
                                                                        value_288 = _Cell(value_287)
                                                                        _stmt_stack[-1].append(value_288)
                                                                        value_289 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_286, value_288)
                                                                        value_290 = value_289
                                                                        value_291 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_290,))
                                                                        _stmt_stack[-1].append(value_291)
                                                                        local_t2p_l7074_eb2fb2357b_291 = value_291
                                                                        _roots.scopes[-1].append(local_t2p_l7074_eb2fb2357b_291)
                                                                    value_293 = local_t2p_l7074_eb2fb2357b_291
                                                                    value_294 = _Cell(value_293)
                                                                    _stmt_stack[-1].append(value_294)
                                                                    value_295 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_294)
                                                                    if value_295:
                                                                        value_297 = local_t2p_l7074_eb2fb2357b_291
                                                                        value_296 = value_297
                                                                    else:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_298 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                _stmt_stack[-1].append(value_298)
                                                                                value_299 = _Cell(value_298)
                                                                                _stmt_stack[-1].append(value_299)
                                                                                value_300 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_299)
                                                                                _stmt_stack[-1].append(value_300)
                                                                                value_301 = _Cell(value_300)
                                                                                _stmt_stack[-1].append(value_301)
                                                                                value_302 = _Cell("primitiveTypes")
                                                                                _stmt_stack[-1].append(value_302)
                                                                                value_303 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_301, value_302)
                                                                                _stmt_stack[-1].append(value_303)
                                                                                local_t2p_l7075_4616c1c0b8_303 = value_303
                                                                                _roots.scopes[-1].append(local_t2p_l7075_4616c1c0b8_303)
                                                                            with _roots.heap.statement_context:
                                                                                value_305 = local_t2p_l7075_4616c1c0b8_303
                                                                                value_306 = _Cell(value_305)
                                                                                _stmt_stack[-1].append(value_306)
                                                                                value_307 = "has"
                                                                                value_308 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_307,))
                                                                                _stmt_stack[-1].append(value_308)
                                                                                value_309 = _Cell(value_308)
                                                                                _stmt_stack[-1].append(value_309)
                                                                                value_310 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_306, value_309)
                                                                                _stmt_stack[-1].append(value_310)
                                                                                local_t2p_l7076_7f6ef483be_310 = value_310
                                                                                _roots.scopes[-1].append(local_t2p_l7076_7f6ef483be_310)
                                                                            with _roots.heap.statement_context:
                                                                                value_312 = local_t2p_l7075_4616c1c0b8_303
                                                                                value_313 = _Cell(value_312)
                                                                                _stmt_stack[-1].append(value_313)
                                                                                value_314 = local_t2p_l7076_7f6ef483be_310
                                                                                value_315 = _Cell(value_314)
                                                                                _stmt_stack[-1].append(value_315)
                                                                                value_316 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_313, value_315)
                                                                                _stmt_stack[-1].append(value_316)
                                                                                local_t2p_l7077_6168e19b1e_316 = value_316
                                                                                _roots.scopes[-1].append(local_t2p_l7077_6168e19b1e_316)
                                                                            value_318 = local_t2p_l7077_6168e19b1e_316
                                                                            value_319 = _Cell(value_318)
                                                                            _stmt_stack[-1].append(value_319)
                                                                            value_320 = local_t2p_l7075_4616c1c0b8_303
                                                                            value_321 = _Cell(value_320)
                                                                            _stmt_stack[-1].append(value_321)
                                                                            value_322 = local_t2p_l7076_7f6ef483be_310
                                                                            value_323 = _Cell(value_322)
                                                                            _stmt_stack[-1].append(value_323)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_324 = local_t2p_l7056_378321b0b5_77.get()
                                                                                    _stmt_stack[-1].append(value_324)
                                                                                    value_325 = _Cell(value_324)
                                                                                    _stmt_stack[-1].append(value_325)
                                                                                    value_326 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_325)
                                                                                    value_327 = value_326
                                                                                    value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                                                                                    _stmt_stack[-1].append(value_328)
                                                                                    value_329 = _Cell(value_328)
                                                                                    _stmt_stack[-1].append(value_329)
                                                                                    value_330 = _roots.keep(_Vector([value_329], 1))
                                                                                    local_t2p_l7078_d22b6cb36c_330 = _roots.bind(_Cell(value_330))
                                                                                value_332 = _roots.keep(local_t2p_l7078_d22b6cb36c_330)
                                                                                value_333 = value_332
                                                                            value_334 = _Cell(value_333)
                                                                            _stmt_stack[-1].append(value_334)
                                                                            value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_319, value_321, value_323, value_334)
                                                                            _stmt_stack[-1].append(value_335)
                                                                            value_336 = value_335
                                                                        value_296 = value_336
                                                                    value_337 = _roots.keep(value_296)
                                                                value_338 = _Cell(value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_338)
                                                                if value_339:
                                                                    with _roots.heap.statement_context:
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_340 = local_t2p_l7048_9bab9c9c06_8.get()
                                                                                _stmt_stack[-1].append(value_340)
                                                                                value_341 = _Cell(value_340)
                                                                                _stmt_stack[-1].append(value_341)
                                                                                value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                                                                                _stmt_stack[-1].append(value_342)
                                                                                local_t2p_l7079_0310016eca_342 = value_342
                                                                                _roots.scopes[-1].append(local_t2p_l7079_0310016eca_342)
                                                                            with _roots.heap.statement_context:
                                                                                value_344 = local_t2p_l7079_0310016eca_342
                                                                                value_345 = _Cell(value_344)
                                                                                _stmt_stack[-1].append(value_345)
                                                                                value_346 = "push"
                                                                                value_347 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_346,))
                                                                                _stmt_stack[-1].append(value_347)
                                                                                value_348 = _Cell(value_347)
                                                                                _stmt_stack[-1].append(value_348)
                                                                                value_349 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_345, value_348)
                                                                                _stmt_stack[-1].append(value_349)
                                                                                local_t2p_l7080_35b2fcf8d0_349 = value_349
                                                                                _roots.scopes[-1].append(local_t2p_l7080_35b2fcf8d0_349)
                                                                            with _roots.heap.statement_context:
                                                                                value_351 = local_t2p_l7079_0310016eca_342
                                                                                value_352 = _Cell(value_351)
                                                                                _stmt_stack[-1].append(value_352)
                                                                                value_353 = local_t2p_l7080_35b2fcf8d0_349
                                                                                value_354 = _Cell(value_353)
                                                                                _stmt_stack[-1].append(value_354)
                                                                                value_355 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_352, value_354)
                                                                                _stmt_stack[-1].append(value_355)
                                                                                local_t2p_l7081_fa7462367e_355 = value_355
                                                                                _roots.scopes[-1].append(local_t2p_l7081_fa7462367e_355)
                                                                            value_357 = local_t2p_l7081_fa7462367e_355
                                                                            value_358 = _Cell(value_357)
                                                                            _stmt_stack[-1].append(value_358)
                                                                            value_359 = local_t2p_l7079_0310016eca_342
                                                                            value_360 = _Cell(value_359)
                                                                            _stmt_stack[-1].append(value_360)
                                                                            value_361 = local_t2p_l7080_35b2fcf8d0_349
                                                                            value_362 = _Cell(value_361)
                                                                            _stmt_stack[-1].append(value_362)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    with _roots.heap.scope_context:
                                                                                        with _roots.heap.statement_context:
                                                                                            value_363 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                                            _stmt_stack[-1].append(value_363)
                                                                                            value_364 = _Cell(value_363)
                                                                                            _stmt_stack[-1].append(value_364)
                                                                                            value_365 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_364)
                                                                                            _stmt_stack[-1].append(value_365)
                                                                                            local_t2p_l7082_cc112da105_365 = value_365
                                                                                            _roots.scopes[-1].append(local_t2p_l7082_cc112da105_365)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_367 = local_t2p_l7082_cc112da105_365
                                                                                            value_368 = _Cell(value_367)
                                                                                            _stmt_stack[-1].append(value_368)
                                                                                            value_369 = "escapeRegex"
                                                                                            value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                                                                                            _stmt_stack[-1].append(value_370)
                                                                                            value_371 = _Cell(value_370)
                                                                                            _stmt_stack[-1].append(value_371)
                                                                                            value_372 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_368, value_371)
                                                                                            _stmt_stack[-1].append(value_372)
                                                                                            local_t2p_l7083_921497341c_372 = value_372
                                                                                            _roots.scopes[-1].append(local_t2p_l7083_921497341c_372)
                                                                                        with _roots.heap.statement_context:
                                                                                            value_374 = local_t2p_l7082_cc112da105_365
                                                                                            value_375 = _Cell(value_374)
                                                                                            _stmt_stack[-1].append(value_375)
                                                                                            value_376 = local_t2p_l7083_921497341c_372
                                                                                            value_377 = _Cell(value_376)
                                                                                            _stmt_stack[-1].append(value_377)
                                                                                            value_378 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_375, value_377)
                                                                                            _stmt_stack[-1].append(value_378)
                                                                                            local_t2p_l7084_b83fef5009_378 = value_378
                                                                                            _roots.scopes[-1].append(local_t2p_l7084_b83fef5009_378)
                                                                                        value_380 = local_t2p_l7084_b83fef5009_378
                                                                                        value_381 = _Cell(value_380)
                                                                                        _stmt_stack[-1].append(value_381)
                                                                                        value_382 = local_t2p_l7082_cc112da105_365
                                                                                        value_383 = _Cell(value_382)
                                                                                        _stmt_stack[-1].append(value_383)
                                                                                        value_384 = local_t2p_l7083_921497341c_372
                                                                                        value_385 = _Cell(value_384)
                                                                                        _stmt_stack[-1].append(value_385)
                                                                                        def value_386():
                                                                                            nonlocal local_t2p_l7055_ce7645f2fb_65
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_387 = ""
                                                                                                    value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                                                                                                    _stmt_stack[-1].append(value_388)
                                                                                                    value_389 = _Cell(value_388)
                                                                                                    _stmt_stack[-1].append(value_389)
                                                                                                    value_390 = local_t2p_l7056_378321b0b5_77.get()
                                                                                                    _stmt_stack[-1].append(value_390)
                                                                                                    value_391 = _Cell(value_390)
                                                                                                    _stmt_stack[-1].append(value_391)
                                                                                                    value_392 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_391)
                                                                                                    _stmt_stack[-1].append(value_392)
                                                                                                    value_393 = _Cell(value_392)
                                                                                                    _stmt_stack[-1].append(value_393)
                                                                                                    value_394 = ""
                                                                                                    value_395 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_394,))
                                                                                                    _stmt_stack[-1].append(value_395)
                                                                                                    value_396 = _Cell(value_395)
                                                                                                    _stmt_stack[-1].append(value_396)
                                                                                                    value_397 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_393, value_396)
                                                                                                    _stmt_stack[-1].append(value_397)
                                                                                                    value_398 = _Cell(value_397)
                                                                                                    _stmt_stack[-1].append(value_398)
                                                                                                    value_399 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_389, value_398)
                                                                                                    _stmt_stack[-1].append(value_399)
                                                                                                    value_400 = _Cell(value_399)
                                                                                                    _stmt_stack[-1].append(value_400)
                                                                                                    value_401 = _roots.keep(_Vector([value_400], 1))
                                                                                                    local_t2p_l7085_c134061273_401 = _roots.bind(_Cell(value_401))
                                                                                                value_403 = _roots.keep(local_t2p_l7085_c134061273_401)
                                                                                                value_404 = value_403
                                                                                            return value_404
                                                                                        value_405 = _roots.keep(value_386())
                                                                                        value_406 = _Cell(value_405)
                                                                                        _stmt_stack[-1].append(value_406)
                                                                                        value_407 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_381, value_383, value_385, value_406)
                                                                                        _stmt_stack[-1].append(value_407)
                                                                                        value_408 = value_407
                                                                                    value_409 = _Cell(value_408)
                                                                                    _stmt_stack[-1].append(value_409)
                                                                                    value_410 = _roots.keep(_Vector([value_409], 1))
                                                                                    local_t2p_l7086_f72483b8b5_410 = _roots.bind(_Cell(value_410))
                                                                                value_412 = _roots.keep(local_t2p_l7086_f72483b8b5_410)
                                                                                value_413 = value_412
                                                                            value_414 = _Cell(value_413)
                                                                            _stmt_stack[-1].append(value_414)
                                                                            value_415 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_358, value_360, value_362, value_414)
                                                                            _stmt_stack[-1].append(value_415)
                                                                            value_416 = value_415
                                                                else:
                                                                    with _roots.heap.statement_context:
                                                                        value_417 = _Cell("Error")
                                                                        _stmt_stack[-1].append(value_417)
                                                                        value_418 = _Cell(True)
                                                                        _stmt_stack[-1].append(value_418)
                                                                        value_419 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_417, value_418)
                                                                        _stmt_stack[-1].append(value_419)
                                                                        value_420 = _Cell(value_419)
                                                                        _stmt_stack[-1].append(value_420)
                                                                        with _roots.heap.scope_context:
                                                                            with _roots.heap.statement_context:
                                                                                value_421 = "Invalid template literal part: "
                                                                                value_422 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_421,))
                                                                                _stmt_stack[-1].append(value_422)
                                                                                value_423 = _Cell(value_422)
                                                                                _stmt_stack[-1].append(value_423)
                                                                                value_424 = local_t2p_l7056_378321b0b5_77.get()
                                                                                _stmt_stack[-1].append(value_424)
                                                                                value_425 = _Cell(value_424)
                                                                                _stmt_stack[-1].append(value_425)
                                                                                value_426 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_425)
                                                                                _stmt_stack[-1].append(value_426)
                                                                                value_427 = _Cell(value_426)
                                                                                _stmt_stack[-1].append(value_427)
                                                                                value_428 = ""
                                                                                value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                                                                                _stmt_stack[-1].append(value_429)
                                                                                value_430 = _Cell(value_429)
                                                                                _stmt_stack[-1].append(value_430)
                                                                                value_431 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_427, value_430)
                                                                                _stmt_stack[-1].append(value_431)
                                                                                value_432 = _Cell(value_431)
                                                                                _stmt_stack[-1].append(value_432)
                                                                                value_433 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_423, value_432)
                                                                                _stmt_stack[-1].append(value_433)
                                                                                value_434 = _Cell(value_433)
                                                                                _stmt_stack[-1].append(value_434)
                                                                                value_435 = _roots.keep(_Vector([value_434], 1))
                                                                                local_t2p_l7087_0cdf0d41c8_435 = _roots.bind(_Cell(value_435))
                                                                            value_437 = _roots.keep(local_t2p_l7087_0cdf0d41c8_435)
                                                                            value_438 = value_437
                                                                        value_439 = _Cell(value_438)
                                                                        _stmt_stack[-1].append(value_439)
                                                                        value_440 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_420, value_439)
                                                                        _stmt_stack[-1].append(value_440)
                                                                        raise _Thrown("_exception_e18b50ad06c684", value_440, True)
                                            value_72()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_441():
                                                nonlocal local_t2p_l7055_ce7645f2fb_65
                                                _stmt_stack.append([])
                                                try:
                                                    value_442 = local_t2p_l7054_3cbc23e2ff_60.get()
                                                    _stmt_stack[-1].append(value_442)
                                                    value_443 = _Cell(value_442)
                                                    _stmt_stack[-1].append(value_443)
                                                    value_444 = local_t2p_l7055_ce7645f2fb_65
                                                    value_445 = value_444 + 1.0
                                                    value_446 = _Cell(value_445)
                                                    _stmt_stack[-1].append(value_446)
                                                    value_447 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_443, value_446)
                                                    local_t2p_l7055_ce7645f2fb_65 = value_447
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_441()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_68:
                                if value_68.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l7088_4113321ca5_447 = _roots.bind(_Cell(value_68.value))
                                        with _roots.heap.statement_context:
                                            value_449 = None
                                            try:
                                                try:
                                                    def value_451():
                                                        nonlocal local_t2p_l7055_ce7645f2fb_65
                                                        with _roots.heap.statement_context:
                                                            value_452 = local_t2p_l7054_3cbc23e2ff_60.get()
                                                            _stmt_stack[-1].append(value_452)
                                                            value_453 = _Cell(value_452)
                                                            _stmt_stack[-1].append(value_453)
                                                            value_454 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_453)
                                                    value_451()
                                                except _Thrown as value_450:
                                                    if value_450.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l7089_c4bf11a821_454 = _roots.bind(_Cell(value_450.value))
                                                    else:
                                                        raise
                                            except BaseException as value_450:
                                                value_449 = value_450
                                            if not isinstance(value_449, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_449):
                                                        pass
                                                except BaseException as value_450:
                                                    value_449 = value_450
                                            if value_449 is not None:
                                                raise value_449
                                        _stmt_stack.append([])
                                        try:
                                            value_456 = local_t2p_l7088_4113321ca5_447.get()
                                            _stmt_stack[-1].append(value_456)
                                            raise _Thrown("_exception_e18b50ad06c684", value_456, True)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                else:
                                    raise
                        except BaseException as value_68:
                            value_67 = value_68
                        if not isinstance(value_67, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_67):
                                    _stmt_stack.append([])
                                    try:
                                        value_457 = local_t2p_l7054_3cbc23e2ff_60.get()
                                        _stmt_stack[-1].append(value_457)
                                        value_458 = _Cell(value_457)
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_458)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_68:
                                value_67 = value_68
                        if value_67 is not None:
                            raise value_67
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_460 = local_t2p_l7046_4b139a2684_3.get()
                        _stmt_stack[-1].append(value_460)
                        value_461 = _Cell(value_460)
                        _stmt_stack[-1].append(value_461)
                        value_462 = _Cell("_zod")
                        _stmt_stack[-1].append(value_462)
                        value_463 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_461, value_462)
                        _stmt_stack[-1].append(value_463)
                        local_t2p_l7090_dc1d86bc79_463 = value_463
                        _roots.scopes[-1].append(local_t2p_l7090_dc1d86bc79_463)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_465 = "pattern"
                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                        local_t2p_l7091_4fa5cae30f_466 = value_466
                        _roots.scopes[-1].append(local_t2p_l7091_4fa5cae30f_466)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_468 = _Cell("RegExp")
                            _stmt_stack[-1].append(value_468)
                            value_469 = _Cell(True)
                            _stmt_stack[-1].append(value_469)
                            value_470 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_468, value_469)
                            _stmt_stack[-1].append(value_470)
                            value_471 = _Cell(value_470)
                            _stmt_stack[-1].append(value_471)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_472 = "^"
                                    value_473 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_472,))
                                    _stmt_stack[-1].append(value_473)
                                    value_474 = _Cell(value_473)
                                    _stmt_stack[-1].append(value_474)
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_475 = local_t2p_l7048_9bab9c9c06_8.get()
                                            _stmt_stack[-1].append(value_475)
                                            value_476 = _Cell(value_475)
                                            _stmt_stack[-1].append(value_476)
                                            value_477 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_476)
                                            _stmt_stack[-1].append(value_477)
                                            local_t2p_l7092_bf8075068c_477 = value_477
                                            _roots.scopes[-1].append(local_t2p_l7092_bf8075068c_477)
                                        with _roots.heap.statement_context:
                                            value_479 = local_t2p_l7092_bf8075068c_477
                                            value_480 = _Cell(value_479)
                                            _stmt_stack[-1].append(value_480)
                                            value_481 = "join"
                                            value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                                            _stmt_stack[-1].append(value_482)
                                            value_483 = _Cell(value_482)
                                            _stmt_stack[-1].append(value_483)
                                            value_484 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_480, value_483)
                                            _stmt_stack[-1].append(value_484)
                                            local_t2p_l7093_062dc24d80_484 = value_484
                                            _roots.scopes[-1].append(local_t2p_l7093_062dc24d80_484)
                                        with _roots.heap.statement_context:
                                            value_486 = local_t2p_l7092_bf8075068c_477
                                            value_487 = _Cell(value_486)
                                            _stmt_stack[-1].append(value_487)
                                            value_488 = local_t2p_l7093_062dc24d80_484
                                            value_489 = _Cell(value_488)
                                            _stmt_stack[-1].append(value_489)
                                            value_490 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_487, value_489)
                                            _stmt_stack[-1].append(value_490)
                                            local_t2p_l7094_4017ea7fe7_490 = value_490
                                            _roots.scopes[-1].append(local_t2p_l7094_4017ea7fe7_490)
                                        value_492 = local_t2p_l7094_4017ea7fe7_490
                                        value_493 = _Cell(value_492)
                                        _stmt_stack[-1].append(value_493)
                                        value_494 = local_t2p_l7092_bf8075068c_477
                                        value_495 = _Cell(value_494)
                                        _stmt_stack[-1].append(value_495)
                                        value_496 = local_t2p_l7093_062dc24d80_484
                                        value_497 = _Cell(value_496)
                                        _stmt_stack[-1].append(value_497)
                                        def value_498():
                                            with _roots.heap.scope_context:
                                                try:
                                                    value_499 = ""
                                                    value_500 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_499,))
                                                    value_501 = _Cell(value_500)
                                                    value_502 = _Vector([value_501], 1)
                                                    local_t2p_l7095_908c5921b0_502 = _roots.bind(_Cell(value_502))
                                                finally:
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                value_504 = _roots.keep(local_t2p_l7095_908c5921b0_502)
                                                value_505 = value_504
                                            return value_505
                                        value_506 = _roots.keep(value_498())
                                        value_507 = _Cell(value_506)
                                        _stmt_stack[-1].append(value_507)
                                        value_508 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_493, value_495, value_497, value_507)
                                        _stmt_stack[-1].append(value_508)
                                        value_509 = value_508
                                    value_510 = _Cell(value_509)
                                    _stmt_stack[-1].append(value_510)
                                    value_511 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_510)
                                    _stmt_stack[-1].append(value_511)
                                    value_512 = _Cell(value_511)
                                    _stmt_stack[-1].append(value_512)
                                    value_513 = "$"
                                    value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_513,))
                                    _stmt_stack[-1].append(value_514)
                                    value_515 = _Cell(value_514)
                                    _stmt_stack[-1].append(value_515)
                                    value_516 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_512, value_515)
                                    _stmt_stack[-1].append(value_516)
                                    value_517 = _Cell(value_516)
                                    _stmt_stack[-1].append(value_517)
                                    value_518 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_474, value_517)
                                    _stmt_stack[-1].append(value_518)
                                    value_519 = _Cell(value_518)
                                    _stmt_stack[-1].append(value_519)
                                    value_520 = _roots.keep(_Vector([value_519], 1))
                                    local_t2p_l7096_753c1dbaf3_520 = _roots.bind(_Cell(value_520))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_522 = _roots.keep(local_t2p_l7096_753c1dbaf3_520)
                                value_523 = value_522
                            value_524 = _Cell(value_523)
                            _stmt_stack[-1].append(value_524)
                            value_525 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_471, value_524)
                            _stmt_stack[-1].append(value_525)
                            local_t2p_l7097_a15ae886d2_525 = value_525
                            _roots.scopes[-1].append(local_t2p_l7097_a15ae886d2_525)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_527 = local_t2p_l7090_dc1d86bc79_463
                            value_528 = _Cell(value_527)
                            _stmt_stack[-1].append(value_528)
                            value_529 = local_t2p_l7091_4fa5cae30f_466
                            value_530 = _Cell(value_529)
                            _stmt_stack[-1].append(value_530)
                            value_531 = local_t2p_l7097_a15ae886d2_525
                            value_532 = _Cell(value_531)
                            _stmt_stack[-1].append(value_532)
                            value_533 = _Cell(True)
                            _stmt_stack[-1].append(value_533)
                            value_534 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_528, value_530, value_532, value_533)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_535 = local_t2p_l7097_a15ae886d2_525
                        value_536 = value_535
                    value_537 = _roots.keep(value_536)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_538 = local_t2p_l7046_4b139a2684_3.get()
                        _stmt_stack[-1].append(value_538)
                        value_539 = _Cell(value_538)
                        _stmt_stack[-1].append(value_539)
                        value_540 = _Cell("_zod")
                        _stmt_stack[-1].append(value_540)
                        value_541 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_539, value_540)
                        _stmt_stack[-1].append(value_541)
                        local_t2p_l7098_55c3d76733_541 = value_541
                        _roots.scopes[-1].append(local_t2p_l7098_55c3d76733_541)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_543 = "parse"
                        value_544 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_543,))
                        local_t2p_l7099_80cd15b541_544 = value_544
                        _roots.scopes[-1].append(local_t2p_l7099_80cd15b541_544)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_546 = _Cell("")
                            _stmt_stack[-1].append(value_546)
                            value_547 = _Cell(2.0)
                            _stmt_stack[-1].append(value_547)
                            value_548 = _Cell("(payload, _ctx) => {\n        if (typeof payload.value !== \"string\") {\n            payload.issues.push({\n                input: payload.value,\n                inst,\n                expected: \"string\",\n                code: \"invalid_type\",\n            });\n            return payload;\n        }\n        inst._zod.pattern.lastIndex = 0;\n        if (!inst._zod.pattern.test(payload.value)) {\n            payload.issues.push({\n                input: payload.value,\n                inst,\n                code: \"invalid_format\",\n                format: def.format ?? \"template_literal\",\n                pattern: inst._zod.pattern.source,\n            });\n            return payload;\n        }\n        return payload;\n    }")
                            _stmt_stack[-1].append(value_548)
                            value_549 = _Cell(False)
                            _stmt_stack[-1].append(value_549)
                            value_550 = _Cell(True)
                            _stmt_stack[-1].append(value_550)
                            value_551 = local_t2p_l7046_4b139a2684_3.get()
                            _stmt_stack[-1].append(value_551)
                            value_552 = _Cell(value_551)
                            _stmt_stack[-1].append(value_552)
                            value_553 = local_t2p_l7047_8ba71cdec0_4.get()
                            _stmt_stack[-1].append(value_553)
                            value_554 = _Cell(value_553)
                            _stmt_stack[-1].append(value_554)
                            def value_555(capture0, capture1):
                                def invoke(argument2, argument3, argument4, argument5):
                                    return unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_767afb1505(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                                def clone():
                                    value_556 = capture0.get()
                                    value_557 = _storage._copy_e18b50ad06c684(value_556, True)
                                    value_558 = _Cell(value_557)
                                    value_559 = capture1.get()
                                    value_560 = _storage._copy_e18b50ad06c684(value_559, True)
                                    value_561 = _Cell(value_560)
                                    return value_555(value_558, value_561)
                                return _Function(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_767afb1505, invoke, clone, state._function_code(unit_31bab27ef392.fn____npm_cache_packages_e149b34141797f1bdf_767afb1505), (state, capture0, capture1,))
                            value_562 = _roots.keep(value_555(value_552, value_554))
                            value_563 = _Cell(value_562)
                            _stmt_stack[-1].append(value_563)
                            value_564 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_546, value_547, value_548, value_549, value_550, value_563)
                            _stmt_stack[-1].append(value_564)
                            local_t2p_l7100_728d0f23f4_564 = value_564
                            _roots.scopes[-1].append(local_t2p_l7100_728d0f23f4_564)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_566 = local_t2p_l7098_55c3d76733_541
                            value_567 = _Cell(value_566)
                            _stmt_stack[-1].append(value_567)
                            value_568 = local_t2p_l7099_80cd15b541_544
                            value_569 = _Cell(value_568)
                            _stmt_stack[-1].append(value_569)
                            value_570 = local_t2p_l7100_728d0f23f4_564
                            value_571 = _Cell(value_570)
                            _stmt_stack[-1].append(value_571)
                            value_572 = _Cell(True)
                            _stmt_stack[-1].append(value_572)
                            value_573 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_567, value_569, value_571, value_572)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_574 = local_t2p_l7100_728d0f23f4_564
                        value_575 = value_574
                    value_576 = _roots.keep(value_575)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_577 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_577)
                raise _Return(value_577)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290(state, local_t2p_l7233_7cf1dede9e_0, local_t2p_l7234_7edd4e3d81_1, local_t2p_l7235_5e4041d979_2, local_t2p_l7236_63bb624412_3, local_t2p_l7237_fcb86d4a55_4, local_t2p_l7238_f05eaaae13_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290, unit_232313f05355, unit_3d0c4d3b503e, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d3b4f73290 = True
    with state._heap.frame(state, (local_t2p_l7233_7cf1dede9e_0, local_t2p_l7234_7edd4e3d81_1, local_t2p_l7235_5e4041d979_2, local_t2p_l7236_63bb624412_3, local_t2p_l7237_fcb86d4a55_4, local_t2p_l7238_f05eaaae13_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("hasPromiseOutput")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l7239_fed4d00f90_9 = value_9
                _roots.scopes[-1].append(local_t2p_l7239_fed4d00f90_9)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l7237_fcb86d4a55_4.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell("value")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_15)
                value_17 = value_16
                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = "function"
                value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_20,))
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_19, value_22)
                value_24 = not (value_23)
                value_25 = value_24
                value_26 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_25,))
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_27)
                if value_28:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_29 = local_t2p_l7237_fcb86d4a55_4.get()
                                _stmt_stack[-1].append(value_29)
                                value_30 = _Cell(value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell("issues")
                                _stmt_stack[-1].append(value_31)
                                value_32 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_30, value_31)
                                _stmt_stack[-1].append(value_32)
                                local_t2p_l7240_258fbce07f_32 = value_32
                                _roots.scopes[-1].append(local_t2p_l7240_258fbce07f_32)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_34 = local_t2p_l7240_258fbce07f_32
                                value_35 = _Cell(value_34)
                                _stmt_stack[-1].append(value_35)
                                value_36 = "push"
                                value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                                _stmt_stack[-1].append(value_37)
                                value_38 = _Cell(value_37)
                                _stmt_stack[-1].append(value_38)
                                value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                                _stmt_stack[-1].append(value_39)
                                local_t2p_l7241_b5addc4f08_39 = value_39
                                _roots.scopes[-1].append(local_t2p_l7241_b5addc4f08_39)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_41 = local_t2p_l7240_258fbce07f_32
                                value_42 = _Cell(value_41)
                                _stmt_stack[-1].append(value_42)
                                value_43 = local_t2p_l7241_b5addc4f08_39
                                value_44 = _Cell(value_43)
                                _stmt_stack[-1].append(value_44)
                                value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                                _stmt_stack[-1].append(value_45)
                                local_t2p_l7242_d3d0cbcde4_45 = value_45
                                _roots.scopes[-1].append(local_t2p_l7242_d3d0cbcde4_45)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_47 = local_t2p_l7242_d3d0cbcde4_45
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = local_t2p_l7240_258fbce07f_32
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = local_t2p_l7241_b5addc4f08_39
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        with _roots.heap.statement_context:
                                            value_53 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsObjectNew_20922____a57459e7b5(state)
                                            _stmt_stack[-1].append(value_53)
                                            local_t2p_l7243_916ff4543d_53 = value_53
                                            _roots.scopes[-1].append(local_t2p_l7243_916ff4543d_53)
                                        with _roots.heap.statement_context:
                                            value_55 = local_t2p_l7243_916ff4543d_53
                                            value_56 = _Cell(value_55)
                                            _stmt_stack[-1].append(value_56)
                                            value_57 = _Cell("code")
                                            _stmt_stack[-1].append(value_57)
                                            value_58 = "invalid_type"
                                            value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                                            _stmt_stack[-1].append(value_59)
                                            value_60 = _Cell(value_59)
                                            _stmt_stack[-1].append(value_60)
                                            value_61 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_56, value_57, value_60)
                                        with _roots.heap.statement_context:
                                            value_62 = local_t2p_l7243_916ff4543d_53
                                            value_63 = _Cell(value_62)
                                            _stmt_stack[-1].append(value_63)
                                            value_64 = _Cell("expected")
                                            _stmt_stack[-1].append(value_64)
                                            value_65 = "function"
                                            value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                            _stmt_stack[-1].append(value_66)
                                            value_67 = _Cell(value_66)
                                            _stmt_stack[-1].append(value_67)
                                            value_68 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_63, value_64, value_67)
                                        with _roots.heap.statement_context:
                                            value_69 = local_t2p_l7243_916ff4543d_53
                                            value_70 = _Cell(value_69)
                                            _stmt_stack[-1].append(value_70)
                                            value_71 = _Cell("input")
                                            _stmt_stack[-1].append(value_71)
                                            value_72 = local_t2p_l7237_fcb86d4a55_4.get()
                                            _stmt_stack[-1].append(value_72)
                                            value_73 = _Cell(value_72)
                                            _stmt_stack[-1].append(value_73)
                                            value_74 = _Cell("value")
                                            _stmt_stack[-1].append(value_74)
                                            value_75 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_73, value_74)
                                            _stmt_stack[-1].append(value_75)
                                            value_76 = _Cell(value_75)
                                            _stmt_stack[-1].append(value_76)
                                            value_77 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_70, value_71, value_76)
                                        with _roots.heap.statement_context:
                                            value_78 = local_t2p_l7243_916ff4543d_53
                                            value_79 = _Cell(value_78)
                                            _stmt_stack[-1].append(value_79)
                                            value_80 = _Cell("inst")
                                            _stmt_stack[-1].append(value_80)
                                            value_81 = local_t2p_l7233_7cf1dede9e_0.get()
                                            _stmt_stack[-1].append(value_81)
                                            value_82 = _Cell(value_81)
                                            _stmt_stack[-1].append(value_82)
                                            value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDefine_36268____381af3d51e(state, value_79, value_80, value_82)
                                        value_84 = local_t2p_l7243_916ff4543d_53
                                        value_85 = value_84
                                    value_86 = _Cell(value_85)
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _roots.keep(_Vector([value_86], 1))
                                    local_t2p_l7244_93ec0a55f9_87 = _roots.bind(_Cell(value_87))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_89 = _roots.keep(local_t2p_l7244_93ec0a55f9_87)
                                value_90 = value_89
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = value_92
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_94 = local_t2p_l7237_fcb86d4a55_4.get()
                        _roots.operands[0].append(value_94)
                        return value_94
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    pass
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_95 = local_t2p_l7239_fed4d00f90_9
                value_96 = _Cell(value_95)
                _stmt_stack[-1].append(value_96)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_97 = local_t2p_l7233_7cf1dede9e_0.get()
                        _stmt_stack[-1].append(value_97)
                        value_98 = _Cell(value_97)
                        _stmt_stack[-1].append(value_98)
                        value_99 = _Cell("_def")
                        _stmt_stack[-1].append(value_99)
                        value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                        _stmt_stack[-1].append(value_100)
                        value_101 = _Cell(value_100)
                        _stmt_stack[-1].append(value_101)
                        value_102 = _Cell("output")
                        _stmt_stack[-1].append(value_102)
                        value_103 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_101, value_102)
                        _stmt_stack[-1].append(value_103)
                        local_t2p_l7245_7a959b7409_103 = value_103
                        _roots.scopes[-1].append(local_t2p_l7245_7a959b7409_103)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_105 = local_t2p_l7245_7a959b7409_103
                    value_106 = _Cell(value_105)
                    _stmt_stack[-1].append(value_106)
                    value_107 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_106)
                    if value_107:
                        value_109 = local_t2p_l7233_7cf1dede9e_0.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = _Cell("_def")
                        _stmt_stack[-1].append(value_111)
                        value_112 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_110, value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = _Cell(value_112)
                        _stmt_stack[-1].append(value_113)
                        value_114 = _Cell("output")
                        _stmt_stack[-1].append(value_114)
                        value_115 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_113, value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell("_zod")
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_116, value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell("def")
                        _stmt_stack[-1].append(value_120)
                        value_121 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_119, value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell("type")
                        _stmt_stack[-1].append(value_123)
                        value_124 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_122, value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = _Cell(value_124)
                        _stmt_stack[-1].append(value_125)
                        value_126 = "promise"
                        value_127 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_126,))
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_125, value_128)
                        value_130 = value_129
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                        _stmt_stack[-1].append(value_131)
                        value_108 = value_131
                    else:
                        value_132 = local_t2p_l7245_7a959b7409_103
                        value_108 = value_132
                    value_133 = _roots.keep(value_108)
                value_134 = _Cell(value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_96, value_134)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_136 = local_t2p_l7239_fed4d00f90_9
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                value_138 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_139)
                if value_140:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_141 = local_t2p_l7237_fcb86d4a55_4.get()
                                local_t2p_l7246_51bf5d24ae_141 = value_141
                                _roots.scopes[-1].append(local_t2p_l7246_51bf5d24ae_141)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_143 = "value"
                                value_144 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_143,))
                                local_t2p_l7247_80ada56a8c_144 = value_144
                                _roots.scopes[-1].append(local_t2p_l7247_80ada56a8c_144)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_146 = local_t2p_l7233_7cf1dede9e_0.get()
                                            local_t2p_l7248_0654b6ec94_146 = value_146
                                            _roots.scopes[-1].append(local_t2p_l7248_0654b6ec94_146)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_148 = local_t2p_l7248_0654b6ec94_146
                                            value_149 = _Cell(value_148)
                                            _stmt_stack[-1].append(value_149)
                                            value_150 = "implementAsync"
                                            value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                            _stmt_stack[-1].append(value_151)
                                            value_152 = _Cell(value_151)
                                            _stmt_stack[-1].append(value_152)
                                            value_153 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_149, value_152)
                                            _stmt_stack[-1].append(value_153)
                                            local_t2p_l7249_dd361b0902_153 = value_153
                                            _roots.scopes[-1].append(local_t2p_l7249_dd361b0902_153)
                                        with _roots.heap.statement_context:
                                            value_155 = local_t2p_l7248_0654b6ec94_146
                                            value_156 = _Cell(value_155)
                                            _stmt_stack[-1].append(value_156)
                                            value_157 = local_t2p_l7249_dd361b0902_153
                                            value_158 = _Cell(value_157)
                                            _stmt_stack[-1].append(value_158)
                                            value_159 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_156, value_158)
                                            _stmt_stack[-1].append(value_159)
                                            local_t2p_l7250_5e32d59d6a_159 = value_159
                                            _roots.scopes[-1].append(local_t2p_l7250_5e32d59d6a_159)
                                        value_161 = local_t2p_l7250_5e32d59d6a_159
                                        value_162 = _Cell(value_161)
                                        _stmt_stack[-1].append(value_162)
                                        value_163 = local_t2p_l7248_0654b6ec94_146
                                        value_164 = _Cell(value_163)
                                        _stmt_stack[-1].append(value_164)
                                        value_165 = local_t2p_l7249_dd361b0902_153
                                        value_166 = _Cell(value_165)
                                        _stmt_stack[-1].append(value_166)
                                        def value_167():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_168 = local_t2p_l7237_fcb86d4a55_4.get()
                                                    _stmt_stack[-1].append(value_168)
                                                    value_169 = _Cell(value_168)
                                                    _stmt_stack[-1].append(value_169)
                                                    value_170 = _Cell("value")
                                                    _stmt_stack[-1].append(value_170)
                                                    value_171 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_169, value_170)
                                                    _stmt_stack[-1].append(value_171)
                                                    value_172 = _Cell(value_171)
                                                    _stmt_stack[-1].append(value_172)
                                                    value_173 = _roots.keep(_Vector([value_172], 1))
                                                    local_t2p_l7251_46f243a554_173 = _roots.bind(_Cell(value_173))
                                                value_175 = _roots.keep(local_t2p_l7251_46f243a554_173)
                                                value_176 = value_175
                                            return value_176
                                        value_177 = _roots.keep(value_167())
                                        value_178 = _Cell(value_177)
                                        _stmt_stack[-1].append(value_178)
                                        value_179 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_162, value_164, value_166, value_178)
                                        _stmt_stack[-1].append(value_179)
                                        value_180 = value_179
                                    local_t2p_l7252_063b238aa4_180 = value_180
                                    _roots.scopes[-1].append(local_t2p_l7252_063b238aa4_180)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_182 = local_t2p_l7246_51bf5d24ae_141
                                    value_183 = _Cell(value_182)
                                    _stmt_stack[-1].append(value_183)
                                    value_184 = local_t2p_l7247_80ada56a8c_144
                                    value_185 = _Cell(value_184)
                                    _stmt_stack[-1].append(value_185)
                                    value_186 = local_t2p_l7252_063b238aa4_180
                                    value_187 = _Cell(value_186)
                                    _stmt_stack[-1].append(value_187)
                                    value_188 = _Cell(True)
                                    _stmt_stack[-1].append(value_188)
                                    value_189 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_183, value_185, value_187, value_188)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_190 = local_t2p_l7252_063b238aa4_180
                                value_191 = value_190
                            value_192 = _roots.keep(value_191)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                else:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_193 = local_t2p_l7237_fcb86d4a55_4.get()
                                local_t2p_l7253_8e8901ebb7_193 = value_193
                                _roots.scopes[-1].append(local_t2p_l7253_8e8901ebb7_193)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            try:
                                value_195 = "value"
                                value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                local_t2p_l7254_57e72759bc_196 = value_196
                                _roots.scopes[-1].append(local_t2p_l7254_57e72759bc_196)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    with _roots.heap.scope_context:
                                        try:
                                            value_198 = local_t2p_l7233_7cf1dede9e_0.get()
                                            local_t2p_l7255_729445c99b_198 = value_198
                                            _roots.scopes[-1].append(local_t2p_l7255_729445c99b_198)
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        with _roots.heap.statement_context:
                                            value_200 = local_t2p_l7255_729445c99b_198
                                            value_201 = _Cell(value_200)
                                            _stmt_stack[-1].append(value_201)
                                            value_202 = "implement"
                                            value_203 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_202,))
                                            _stmt_stack[-1].append(value_203)
                                            value_204 = _Cell(value_203)
                                            _stmt_stack[-1].append(value_204)
                                            value_205 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_201, value_204)
                                            _stmt_stack[-1].append(value_205)
                                            local_t2p_l7256_5bff1ac437_205 = value_205
                                            _roots.scopes[-1].append(local_t2p_l7256_5bff1ac437_205)
                                        with _roots.heap.statement_context:
                                            value_207 = local_t2p_l7255_729445c99b_198
                                            value_208 = _Cell(value_207)
                                            _stmt_stack[-1].append(value_208)
                                            value_209 = local_t2p_l7256_5bff1ac437_205
                                            value_210 = _Cell(value_209)
                                            _stmt_stack[-1].append(value_210)
                                            value_211 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_208, value_210)
                                            _stmt_stack[-1].append(value_211)
                                            local_t2p_l7257_d65b9a01a2_211 = value_211
                                            _roots.scopes[-1].append(local_t2p_l7257_d65b9a01a2_211)
                                        value_213 = local_t2p_l7257_d65b9a01a2_211
                                        value_214 = _Cell(value_213)
                                        _stmt_stack[-1].append(value_214)
                                        value_215 = local_t2p_l7255_729445c99b_198
                                        value_216 = _Cell(value_215)
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = local_t2p_l7256_5bff1ac437_205
                                        value_218 = _Cell(value_217)
                                        _stmt_stack[-1].append(value_218)
                                        def value_219():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_220 = local_t2p_l7237_fcb86d4a55_4.get()
                                                    _stmt_stack[-1].append(value_220)
                                                    value_221 = _Cell(value_220)
                                                    _stmt_stack[-1].append(value_221)
                                                    value_222 = _Cell("value")
                                                    _stmt_stack[-1].append(value_222)
                                                    value_223 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_221, value_222)
                                                    _stmt_stack[-1].append(value_223)
                                                    value_224 = _Cell(value_223)
                                                    _stmt_stack[-1].append(value_224)
                                                    value_225 = _roots.keep(_Vector([value_224], 1))
                                                    local_t2p_l7258_ca285fa293_225 = _roots.bind(_Cell(value_225))
                                                value_227 = _roots.keep(local_t2p_l7258_ca285fa293_225)
                                                value_228 = value_227
                                            return value_228
                                        value_229 = _roots.keep(value_219())
                                        value_230 = _Cell(value_229)
                                        _stmt_stack[-1].append(value_230)
                                        value_231 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_214, value_216, value_218, value_230)
                                        _stmt_stack[-1].append(value_231)
                                        value_232 = value_231
                                    local_t2p_l7259_bd2cf03bec_232 = value_232
                                    _roots.scopes[-1].append(local_t2p_l7259_bd2cf03bec_232)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_234 = local_t2p_l7253_8e8901ebb7_193
                                    value_235 = _Cell(value_234)
                                    _stmt_stack[-1].append(value_235)
                                    value_236 = local_t2p_l7254_57e72759bc_196
                                    value_237 = _Cell(value_236)
                                    _stmt_stack[-1].append(value_237)
                                    value_238 = local_t2p_l7259_bd2cf03bec_232
                                    value_239 = _Cell(value_238)
                                    _stmt_stack[-1].append(value_239)
                                    value_240 = _Cell(True)
                                    _stmt_stack[-1].append(value_240)
                                    value_241 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_235, value_237, value_239, value_240)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_242 = local_t2p_l7259_bd2cf03bec_232
                                value_243 = value_242
                            value_244 = _roots.keep(value_243)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_245 = local_t2p_l7237_fcb86d4a55_4.get()
                _roots.operands[0].append(value_245)
                return value_245
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_246 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_246)
                return value_246
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7(state, local_t2p_l7421_fdc8d6c993_0, local_t2p_l7422_dcc7cfabf7_1, local_t2p_l7423_c61bc54d61_2, local_t2p_l7424_d7ee11a0b2_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7, unit_2128f912f635, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_c as unit_2128f912f635
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8745a1ded7 = True
    with state._heap.frame(state, (local_t2p_l7421_fdc8d6c993_0, local_t2p_l7422_dcc7cfabf7_1, local_t2p_l7423_c61bc54d61_2, local_t2p_l7424_d7ee11a0b2_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l7424_d7ee11a0b2_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l7421_fdc8d6c993_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l7422_dcc7cfabf7_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l7424_d7ee11a0b2_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_2128f912f635.fn____npm_cache_packages_e149b34141797f1bdf_db90328293(state, value_6, value_8, value_10, value_15)
                _stmt_stack[-1].append(value_16)
                _roots.operands[0].append(value_16)
                return value_16
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc = False
def fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc(state, local_t2p_l7425_2758334377_0, local_t2p_l7426_34a9f8e9c7_1, local_t2p_l7427_bc79fff55b_2, local_t2p_l7428_7409ba9fa4_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc:
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d33a6009cc = True
    with state._heap.frame(state, (local_t2p_l7425_2758334377_0, local_t2p_l7426_34a9f8e9c7_1, local_t2p_l7427_bc79fff55b_2, local_t2p_l7428_7409ba9fa4_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_5 = local_t2p_l7428_7409ba9fa4_3.get()
                                _stmt_stack[-1].append(value_5)
                                value_6 = _Cell(value_5)
                                _stmt_stack[-1].append(value_6)
                                value_7 = _Cell("innerType")
                                _stmt_stack[-1].append(value_7)
                                value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                                _stmt_stack[-1].append(value_8)
                                local_t2p_l7429_e7b1381533_8 = value_8
                                _roots.scopes[-1].append(local_t2p_l7429_e7b1381533_8)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_10 = local_t2p_l7429_e7b1381533_8
                            value_11 = value_10.tag
                            value_12 = value_11 == 0
                            value_13 = value_12
                            if not value_12:
                                value_14 = local_t2p_l7429_e7b1381533_8
                                value_15 = value_14.tag
                                value_16 = value_15 == 1
                                value_13 = value_16
                            if value_13:
                                value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_18)
                                value_17 = value_18
                            else:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_19 = local_t2p_l7429_e7b1381533_8
                                        value_20 = _Cell(value_19)
                                        _stmt_stack[-1].append(value_20)
                                        value_21 = _Cell("_zod")
                                        _stmt_stack[-1].append(value_21)
                                        value_22 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_20, value_21)
                                        _stmt_stack[-1].append(value_22)
                                        local_t2p_l7430_a9e207c949_22 = value_22
                                        _roots.scopes[-1].append(local_t2p_l7430_a9e207c949_22)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_24 = local_t2p_l7430_a9e207c949_22
                                    value_25 = value_24.tag
                                    value_26 = value_25 == 0
                                    value_27 = value_26
                                    if not value_26:
                                        value_28 = local_t2p_l7430_a9e207c949_22
                                        value_29 = value_28.tag
                                        value_30 = value_29 == 1
                                        value_27 = value_30
                                    if value_27:
                                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                        _stmt_stack[-1].append(value_32)
                                        value_31 = value_32
                                    else:
                                        value_33 = local_t2p_l7430_a9e207c949_22
                                        value_34 = _Cell(value_33)
                                        _stmt_stack[-1].append(value_34)
                                        value_35 = _Cell("optin")
                                        _stmt_stack[-1].append(value_35)
                                        value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                        _stmt_stack[-1].append(value_36)
                                        value_31 = value_36
                                    value_37 = _roots.keep(value_31)
                                value_17 = value_37
                            value_38 = _roots.keep(value_17)
                        local_t2p_l7431_fa5fc9dd74_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l7431_fa5fc9dd74_38)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_40 = local_t2p_l7431_fa5fc9dd74_38
                    value_41 = value_40.tag
                    value_42 = value_41 == 0
                    value_43 = value_42
                    if not value_42:
                        value_44 = local_t2p_l7431_fa5fc9dd74_38
                        value_45 = value_44.tag
                        value_46 = value_45 == 1
                        value_43 = value_46
                    if value_43:
                        value_48 = _Cell("undefined")
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(True)
                        _stmt_stack[-1].append(value_49)
                        value_50 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_48, value_49)
                        _stmt_stack[-1].append(value_50)
                        value_47 = value_50
                    else:
                        value_51 = local_t2p_l7431_fa5fc9dd74_38
                        value_47 = value_51
                    value_52 = _roots.keep(value_47)
                _roots.operands[0].append(value_52)
                return value_52
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0e48e458ee = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_3e7a834555.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b = False
def fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_165cdcfc1b = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_99733d6015.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f = False
def fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f, unit_4232b63ffcb1, unit_8bbb157562b1
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f:
        from pcc_npm_zod.units.v4.core.schemas_204971f2e2.functions import part_b as unit_4232b63ffcb1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4046feb49f = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_schemas_js:57106")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell("mergeValues")
                _stmt_stack[-1].append(value_2)
                value_3 = _Cell(2.0)
                _stmt_stack[-1].append(value_3)
                value_4 = _Cell("function mergeValues(a, b) {\n    // const aType = parse.t(a);\n    // const bType = parse.t(b);\n    if (a === b) {\n        return { valid: true, data: a };\n    }\n    if (a instanceof Date && b instanceof Date && +a === +b) {\n        return { valid: true, data: a };\n    }\n    if (util.isPlainObject(a) && util.isPlainObject(b)) {\n        const bKeys = Object.keys(b);\n        const sharedKeys = Object.keys(a).filter((key) => bKeys.indexOf(key) !== -1);\n        const newObj = { ...a, ...b };\n        if (Object.prototype.hasOwnProperty.call(newObj, \"__proto__\"))\n            delete newObj.__proto__;\n        for (const key of sharedKeys) {\n            if (key === \"__proto__\")\n                continue;\n            const sharedValue = mergeValues(a[key], b[key]);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [key, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newObj[key] = sharedValue.data;\n        }\n        return { valid: true, data: newObj };\n    }\n    if (Array.isArray(a) && Array.isArray(b)) {\n        if (a.length !== b.length) {\n            return { valid: false, mergeErrorPath: [] };\n        }\n        const newArray = [];\n        for (let index = 0; index < a.length; index++) {\n            const itemA = a[index];\n            const itemB = b[index];\n            const sharedValue = mergeValues(itemA, itemB);\n            if (!sharedValue.valid) {\n                return {\n                    valid: false,\n                    mergeErrorPath: [index, ...sharedValue.mergeErrorPath],\n                };\n            }\n            newArray.push(sharedValue.data);\n        }\n        return { valid: true, data: newArray };\n    }\n    return { valid: false, mergeErrorPath: [] };\n}")
                _stmt_stack[-1].append(value_4)
                value_5 = _Cell(True)
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(True)
                _stmt_stack[-1].append(value_6)
                def value_7():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_7()
                    return _Function(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b, invoke, clone, state._function_code(unit_4232b63ffcb1.fn____npm_cache_packages_e149b34141797f1bdf_1251c0dd3b), (state, ))
                value_8 = _roots.keep(value_7())
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1, value_2, value_3, value_4, value_5, value_6, value_9)
                _stmt_stack[-1].append(value_10)
                _roots.operands[0].append(value_10)
                return value_10
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8e16969bf3 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_fac6fa151f.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73, unit_cf4162918c00
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73:
        from pcc_npm_zod.units.v4.core import schemas_204971f2e2 as unit_cf4162918c00
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44901a8a73 = True
    with state._heap.lock:
        _leaf_result = None
        try:
            value_1 = state.global____npm_cache_packages_e149b34141797f1bdf_b810258850.get()
            _leaf_result = value_1
            return _leaf_result
        finally:
            state._heap.poll((state, _leaf_result))

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a = False
def fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9eeb08823a = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodType")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_eb6f3c83b8 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("URL_BAD_FORMAT")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ea5be28c0 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("base64urlCharset")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab = False
def fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_80c06352ab = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodDate")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9ef552d611 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("mapSize")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2e52fcd137 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodXor")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9e9aeb9d86 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("$ZodNonOptional")
                _stmt_stack[-1].append(value_1)
                value_2 = _Cell(False)
                _stmt_stack[-1].append(value_2)
                value_3 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1, value_2)
                _stmt_stack[-1].append(value_3)
                _roots.operands[0].append(value_3)
                return value_3
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
