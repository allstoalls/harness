# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8(state, local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4, local_t2p_l19_4c1a73dcb3_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8, unit_232313f05355, unit_27fa1200fdb8, unit_2b68c174cbd6, unit_30358faf9bf1, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fb72d46400, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_dc97b9edc751, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_0 as unit_30358faf9bf1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7 import types as unit_c5fb72d46400
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_3 as unit_dc97b9edc751
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d14d7ed0b8 = True
    with state._heap.frame(state, (local_t2p_l14_1e0578a88a_0, local_t2p_l15_c11a0aeb31_1, local_t2p_l16_0ee134e0ea_2, local_t2p_l17_abcbcd630c_3, local_t2p_l18_8601e4b9fd_4, local_t2p_l19_4c1a73dcb3_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("cached")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l20_414de710bd_9 = value_9
                _roots.scopes[-1].append(local_t2p_l20_414de710bd_9)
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
                value_11 = _Cell("result")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(True)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l21_5df930dc86_13 = value_13
                _roots.scopes[-1].append(local_t2p_l21_5df930dc86_13)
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
                value_15 = _Cell("check")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(False)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                local_t2p_l22_ac72df1520_17 = _roots.bind(_Cell(value_17))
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
                value_19 = _Cell("shape")
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(False)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                local_t2p_l23_70c7383ef8_21 = _roots.bind(_Cell(value_21))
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
                value_23 = _Cell("merge")
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(False)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                local_t2p_l24_80c640f929_25 = _roots.bind(_Cell(value_25))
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
                value_27 = _Cell("def")
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(False)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                local_t2p_l25_e68f9c066f_29 = _roots.bind(_Cell(value_29))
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
                value_31 = _Cell("kind")
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell(False)
                _stmt_stack[-1].append(value_32)
                value_33 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_31, value_32)
                _stmt_stack[-1].append(value_33)
                local_t2p_l26_3953cfda15_33 = _roots.bind(_Cell(value_33))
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
                value_35 = local_t2p_l20_414de710bd_9
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_37 = state.global____npm_cache_packages_e149b34141797f1bdf_5331ee6b05.get()
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = _Cell("recursive")
                        _stmt_stack[-1].append(value_39)
                        value_40 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_38, value_39)
                        _stmt_stack[-1].append(value_40)
                        local_t2p_l27_bbe1d21ecf_40 = value_40
                        _roots.scopes[-1].append(local_t2p_l27_bbe1d21ecf_40)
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
                        value_42 = local_t2p_l27_bbe1d21ecf_40
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = "get"
                        value_45 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_44,))
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        value_47 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_43, value_46)
                        _stmt_stack[-1].append(value_47)
                        local_t2p_l28_fa5f01525c_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l28_fa5f01525c_47)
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
                        value_49 = local_t2p_l27_bbe1d21ecf_40
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = local_t2p_l28_fa5f01525c_47
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_50, value_52)
                        _stmt_stack[-1].append(value_53)
                        local_t2p_l29_4c5d1997b2_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_53)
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
                    value_55 = local_t2p_l29_4c5d1997b2_53
                    value_56 = _Cell(value_55)
                    _stmt_stack[-1].append(value_56)
                    value_57 = local_t2p_l27_bbe1d21ecf_40
                    value_58 = _Cell(value_57)
                    _stmt_stack[-1].append(value_58)
                    value_59 = local_t2p_l28_fa5f01525c_47
                    value_60 = _Cell(value_59)
                    _stmt_stack[-1].append(value_60)
                    with _roots.heap.scope_context:
                        try:
                            value_61 = local_t2p_l17_abcbcd630c_3.get()
                            value_62 = _Cell(value_61)
                            value_63 = _Vector([value_62], 1)
                            local_t2p_l30_f4b3324412_63 = _roots.bind(_Cell(value_63))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_65 = _roots.keep(local_t2p_l30_f4b3324412_63)
                        value_66 = value_65
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    value_68 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_56, value_58, value_60, value_67)
                    _stmt_stack[-1].append(value_68)
                    value_69 = value_68
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_36, value_70)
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
                value_72 = local_t2p_l20_414de710bd_9
                value_73 = _Cell(value_72)
                _stmt_stack[-1].append(value_73)
                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = _Cell("undefined")
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(True)
                _stmt_stack[-1].append(value_77)
                value_78 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_76, value_77)
                _stmt_stack[-1].append(value_78)
                value_79 = _Cell(value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_75, value_79)
                value_81 = not (value_80)
                value_82 = value_81
                value_83 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_82,))
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell(value_83)
                _stmt_stack[-1].append(value_84)
                value_85 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_84)
                if value_85:
                    _stmt_stack.append([])
                    try:
                        value_86 = local_t2p_l20_414de710bd_9
                        value_87 = _Cell(value_86)
                        _stmt_stack[-1].append(value_87)
                        value_88 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_87)
                        _stmt_stack[-1].append(value_88)
                        value_89 = _Cell(value_88)
                        _stmt_stack[-1].append(value_89)
                        value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_89)
                        if value_90:
                            value_92 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91.get()
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell("PROVEN")
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_93, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_91 = value_95
                        else:
                            value_96 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell("NONE")
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_97, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_91 = value_99
                        raise _Return(value_91)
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
                    try:
                        value_100 = local_t2p_l18_8601e4b9fd_4.get()
                        local_t2p_l31_c45a39a612_100 = value_100
                        _roots.scopes[-1].append(local_t2p_l31_c45a39a612_100)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_102 = local_t2p_l31_c45a39a612_100
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = "has"
                        value_105 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_104,))
                        _stmt_stack[-1].append(value_105)
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_103, value_106)
                        _stmt_stack[-1].append(value_107)
                        local_t2p_l32_adacdc6612_107 = value_107
                        _roots.scopes[-1].append(local_t2p_l32_adacdc6612_107)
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
                        value_109 = local_t2p_l31_c45a39a612_100
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = local_t2p_l32_adacdc6612_107
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_110, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l33_2273933e52_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l33_2273933e52_113)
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
                    value_115 = local_t2p_l33_2273933e52_113
                    value_116 = _Cell(value_115)
                    _stmt_stack[-1].append(value_116)
                    value_117 = local_t2p_l31_c45a39a612_100
                    value_118 = _Cell(value_117)
                    _stmt_stack[-1].append(value_118)
                    value_119 = local_t2p_l32_adacdc6612_107
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    with _roots.heap.scope_context:
                        try:
                            value_121 = local_t2p_l17_abcbcd630c_3.get()
                            value_122 = _Cell(value_121)
                            value_123 = _Vector([value_122], 1)
                            local_t2p_l34_ff37ecc8ca_123 = _roots.bind(_Cell(value_123))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_125 = _roots.keep(local_t2p_l34_ff37ecc8ca_123)
                        value_126 = value_125
                    value_127 = _Cell(value_126)
                    _stmt_stack[-1].append(value_127)
                    value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_116, value_118, value_120, value_127)
                    _stmt_stack[-1].append(value_128)
                    value_129 = value_128
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_130)
                if value_131:
                    _stmt_stack.append([])
                    try:
                        value_132 = state.global____npm_cache_packages_e149b34141797f1bdf_7c7ebd1d91.get()
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(value_132)
                        _stmt_stack[-1].append(value_133)
                        value_134 = _Cell("PROVEN")
                        _stmt_stack[-1].append(value_134)
                        value_135 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_133, value_134)
                        _stmt_stack[-1].append(value_135)
                        raise _Return(value_135)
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
                    try:
                        value_136 = local_t2p_l18_8601e4b9fd_4.get()
                        local_t2p_l35_b2aa569bbd_136 = value_136
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_136)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_138 = local_t2p_l35_b2aa569bbd_136
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = "add"
                        value_141 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_140,))
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(value_141)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_139, value_142)
                        _stmt_stack[-1].append(value_143)
                        local_t2p_l36_817f2a98e4_143 = value_143
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_143)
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
                        value_145 = local_t2p_l35_b2aa569bbd_136
                        value_146 = _Cell(value_145)
                        _stmt_stack[-1].append(value_146)
                        value_147 = local_t2p_l36_817f2a98e4_143
                        value_148 = _Cell(value_147)
                        _stmt_stack[-1].append(value_148)
                        value_149 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_146, value_148)
                        _stmt_stack[-1].append(value_149)
                        local_t2p_l37_91a9f6584d_149 = value_149
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_149)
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
                    value_151 = local_t2p_l37_91a9f6584d_149
                    value_152 = _Cell(value_151)
                    _stmt_stack[-1].append(value_152)
                    value_153 = local_t2p_l35_b2aa569bbd_136
                    value_154 = _Cell(value_153)
                    _stmt_stack[-1].append(value_154)
                    value_155 = local_t2p_l36_817f2a98e4_143
                    value_156 = _Cell(value_155)
                    _stmt_stack[-1].append(value_156)
                    with _roots.heap.scope_context:
                        try:
                            value_157 = local_t2p_l17_abcbcd630c_3.get()
                            value_158 = _Cell(value_157)
                            value_159 = _Vector([value_158], 1)
                            local_t2p_l38_1ba6fabe56_159 = _roots.bind(_Cell(value_159))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_161 = _roots.keep(local_t2p_l38_1ba6fabe56_159)
                        value_162 = value_161
                    value_163 = _Cell(value_162)
                    _stmt_stack[-1].append(value_163)
                    value_164 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_152, value_154, value_156, value_163)
                    _stmt_stack[-1].append(value_164)
                    value_165 = value_164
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
                value_166 = local_t2p_l21_5df930dc86_13
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                _stmt_stack[-1].append(value_168)
                value_169 = _Cell(value_168)
                _stmt_stack[-1].append(value_169)
                value_170 = _Cell("NONE")
                _stmt_stack[-1].append(value_170)
                value_171 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_169, value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_167, value_172)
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
                value_174 = local_t2p_l22_ac72df1520_17.get()
                _stmt_stack[-1].append(value_174)
                value_175 = _Cell(value_174)
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("check")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(1.0)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("(child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    }")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(False)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(True)
                _stmt_stack[-1].append(value_180)
                value_181 = local_t2p_l18_8601e4b9fd_4.get()
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell(value_181)
                _stmt_stack[-1].append(value_182)
                value_183 = local_t2p_l19_4c1a73dcb3_5.get()
                _stmt_stack[-1].append(value_183)
                value_184 = _Cell(value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = local_t2p_l21_5df930dc86_13
                value_186 = _Cell(value_185)
                _stmt_stack[-1].append(value_186)
                def value_187(capture0, capture1, capture2):
                    def invoke(argument3, argument4, argument5, argument6):
                        return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                    def clone():
                        value_188 = capture0.get()
                        value_189 = _storage._copy_e18b50ad06c684(value_188, True)
                        value_190 = _Cell(value_189)
                        value_191 = capture1.get()
                        value_192 = _storage._copy_e18b50ad06c684(value_191, True)
                        value_193 = _Cell(value_192)
                        value_194 = capture2.get()
                        value_195 = _Cell(value_194)
                        return value_187(value_190, value_193, value_195)
                    return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_c874b4c9d6), (state, capture0, capture1, capture2,))
                value_196 = _roots.keep(value_187(value_182, value_184, value_186))
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_176, value_177, value_178, value_179, value_180, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_175, value_199)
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
                value_201 = local_t2p_l23_70c7383ef8_21.get()
                _stmt_stack[-1].append(value_201)
                value_202 = _Cell(value_201)
                _stmt_stack[-1].append(value_202)
                value_203 = _Cell("shape")
                _stmt_stack[-1].append(value_203)
                value_204 = _Cell(2.0)
                _stmt_stack[-1].append(value_204)
                value_205 = _Cell("(sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    }")
                _stmt_stack[-1].append(value_205)
                value_206 = _Cell(False)
                _stmt_stack[-1].append(value_206)
                value_207 = _Cell(True)
                _stmt_stack[-1].append(value_207)
                value_208 = local_t2p_l18_8601e4b9fd_4.get()
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(value_208)
                _stmt_stack[-1].append(value_209)
                value_210 = local_t2p_l19_4c1a73dcb3_5.get()
                _stmt_stack[-1].append(value_210)
                value_211 = _Cell(value_210)
                _stmt_stack[-1].append(value_211)
                def value_212(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_cae8641961(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_213 = capture0.get()
                        value_214 = _storage._copy_e18b50ad06c684(value_213, True)
                        value_215 = _Cell(value_214)
                        value_216 = capture1.get()
                        value_217 = _storage._copy_e18b50ad06c684(value_216, True)
                        value_218 = _Cell(value_217)
                        return value_212(value_215, value_218)
                    return _Function(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_cae8641961, invoke, clone, state._function_code(unit_30358faf9bf1.fn____npm_cache_packages_e149b34141797f1bdf_cae8641961), (state, capture0, capture1,))
                value_219 = _roots.keep(value_212(value_209, value_211))
                value_220 = _Cell(value_219)
                _stmt_stack[-1].append(value_220)
                value_221 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_203, value_204, value_205, value_206, value_207, value_220)
                _stmt_stack[-1].append(value_221)
                value_222 = _Cell(value_221)
                _stmt_stack[-1].append(value_222)
                value_223 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_202, value_222)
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
                value_224 = local_t2p_l24_80c640f929_25.get()
                _stmt_stack[-1].append(value_224)
                value_225 = _Cell(value_224)
                _stmt_stack[-1].append(value_225)
                value_226 = _Cell("merge")
                _stmt_stack[-1].append(value_226)
                value_227 = _Cell(1.0)
                _stmt_stack[-1].append(value_227)
                value_228 = _Cell("(answer) => {\n        if (answer > result)\n            result = answer;\n    }")
                _stmt_stack[-1].append(value_228)
                value_229 = _Cell(False)
                _stmt_stack[-1].append(value_229)
                value_230 = _Cell(True)
                _stmt_stack[-1].append(value_230)
                value_231 = local_t2p_l21_5df930dc86_13
                value_232 = _Cell(value_231)
                _stmt_stack[-1].append(value_232)
                def value_233(capture0):
                    def invoke(argument1, argument2, argument3, argument4):
                        return unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                    def clone():
                        value_234 = capture0.get()
                        value_235 = _Cell(value_234)
                        return value_233(value_235)
                    return _Function(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368, invoke, clone, state._function_code(unit_dc97b9edc751.fn____npm_cache_packages_e149b34141797f1bdf_0d7e669368), (state, capture0,))
                value_236 = _roots.keep(value_233(value_232))
                value_237 = _Cell(value_236)
                _stmt_stack[-1].append(value_237)
                value_238 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_226, value_227, value_228, value_229, value_230, value_237)
                _stmt_stack[-1].append(value_238)
                value_239 = _Cell(value_238)
                _stmt_stack[-1].append(value_239)
                value_240 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_225, value_239)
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
                value_241 = local_t2p_l25_e68f9c066f_29.get()
                _stmt_stack[-1].append(value_241)
                value_242 = _Cell(value_241)
                _stmt_stack[-1].append(value_242)
                value_243 = local_t2p_l17_abcbcd630c_3.get()
                _stmt_stack[-1].append(value_243)
                value_244 = _Cell(value_243)
                _stmt_stack[-1].append(value_244)
                value_245 = _Cell("_zod")
                _stmt_stack[-1].append(value_245)
                value_246 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_244, value_245)
                _stmt_stack[-1].append(value_246)
                value_247 = _Cell(value_246)
                _stmt_stack[-1].append(value_247)
                value_248 = _Cell("def")
                _stmt_stack[-1].append(value_248)
                value_249 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_247, value_248)
                _stmt_stack[-1].append(value_249)
                value_250 = _Cell(value_249)
                _stmt_stack[-1].append(value_250)
                value_251 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_242, value_250)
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
                value_252 = local_t2p_l26_3953cfda15_33.get()
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = local_t2p_l25_e68f9c066f_29.get()
                _stmt_stack[-1].append(value_254)
                value_255 = _Cell(value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = _Cell(value_256)
                _stmt_stack[-1].append(value_257)
                value_258 = _Cell("type")
                _stmt_stack[-1].append(value_258)
                value_259 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_257, value_258)
                _stmt_stack[-1].append(value_259)
                value_260 = _Cell(value_259)
                _stmt_stack[-1].append(value_260)
                value_261 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_253, value_260)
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
                        value_262 = local_t2p_l26_3953cfda15_33.get()
                        _stmt_stack[-1].append(value_262)
                        value_263 = _Cell(value_262)
                        _stmt_stack[-1].append(value_263)
                        value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                        _stmt_stack[-1].append(value_264)
                        local_t2p_l39_f5e4bdac94_264 = value_264
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_264)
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
                        local_t2p_l40_8779ef86a9_265 = 41
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_267 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_269 = local_t2p_l40_8779ef86a9_265
                                    value_270 = value_269 == 41
                                    value_271 = value_270
                                    if value_270:
                                        value_272 = local_t2p_l39_f5e4bdac94_264
                                        value_273 = "object"
                                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_273,))
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = _storage._equal_e18b50ad06c684(value_272, value_274)
                                        value_271 = value_275
                                    if value_271:
                                        def value_276():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_276()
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
                                    value_277 = local_t2p_l40_8779ef86a9_265
                                    value_278 = value_277 == 41
                                    value_279 = value_278
                                    if value_278:
                                        value_280 = local_t2p_l39_f5e4bdac94_264
                                        value_281 = "array"
                                        value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                        _stmt_stack[-1].append(value_282)
                                        value_283 = _storage._equal_e18b50ad06c684(value_280, value_282)
                                        value_279 = value_283
                                    if value_279:
                                        def value_284():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_284()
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
                                    value_285 = local_t2p_l40_8779ef86a9_265
                                    value_286 = value_285 == 41
                                    value_287 = value_286
                                    if value_286:
                                        value_288 = local_t2p_l39_f5e4bdac94_264
                                        value_289 = "tuple"
                                        value_290 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_289,))
                                        _stmt_stack[-1].append(value_290)
                                        value_291 = _storage._equal_e18b50ad06c684(value_288, value_290)
                                        value_287 = value_291
                                    if value_287:
                                        def value_292():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_292()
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
                                    value_293 = local_t2p_l40_8779ef86a9_265
                                    value_294 = value_293 == 41
                                    value_295 = value_294
                                    if value_294:
                                        value_296 = local_t2p_l39_f5e4bdac94_264
                                        value_297 = "record"
                                        value_298 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_297,))
                                        _stmt_stack[-1].append(value_298)
                                        value_299 = _storage._equal_e18b50ad06c684(value_296, value_298)
                                        value_295 = value_299
                                    if value_295:
                                        def value_300():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_300()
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
                                    value_301 = local_t2p_l40_8779ef86a9_265
                                    value_302 = value_301 == 41
                                    value_303 = value_302
                                    if value_302:
                                        value_304 = local_t2p_l39_f5e4bdac94_264
                                        value_305 = "map"
                                        value_306 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_305,))
                                        _stmt_stack[-1].append(value_306)
                                        value_307 = _storage._equal_e18b50ad06c684(value_304, value_306)
                                        value_303 = value_307
                                    if value_303:
                                        def value_308():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_308()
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
                                    value_309 = local_t2p_l40_8779ef86a9_265
                                    value_310 = value_309 == 41
                                    value_311 = value_310
                                    if value_310:
                                        value_312 = local_t2p_l39_f5e4bdac94_264
                                        value_313 = "set"
                                        value_314 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_313,))
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _storage._equal_e18b50ad06c684(value_312, value_314)
                                        value_311 = value_315
                                    if value_311:
                                        def value_316():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_316()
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
                                    value_317 = local_t2p_l40_8779ef86a9_265
                                    value_318 = value_317 == 41
                                    value_319 = value_318
                                    if value_318:
                                        value_320 = local_t2p_l39_f5e4bdac94_264
                                        value_321 = "union"
                                        value_322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_321,))
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = _storage._equal_e18b50ad06c684(value_320, value_322)
                                        value_319 = value_323
                                    if value_319:
                                        def value_324():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_324()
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
                                    value_325 = local_t2p_l40_8779ef86a9_265
                                    value_326 = value_325 == 41
                                    value_327 = value_326
                                    if value_326:
                                        value_328 = local_t2p_l39_f5e4bdac94_264
                                        value_329 = "intersection"
                                        value_330 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_329,))
                                        _stmt_stack[-1].append(value_330)
                                        value_331 = _storage._equal_e18b50ad06c684(value_328, value_330)
                                        value_327 = value_331
                                    if value_327:
                                        def value_332():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_332()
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
                                    value_333 = local_t2p_l40_8779ef86a9_265
                                    value_334 = value_333 == 41
                                    value_335 = value_334
                                    if value_334:
                                        value_336 = local_t2p_l39_f5e4bdac94_264
                                        value_337 = "optional"
                                        value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                                        _stmt_stack[-1].append(value_338)
                                        value_339 = _storage._equal_e18b50ad06c684(value_336, value_338)
                                        value_335 = value_339
                                    if value_335:
                                        def value_340():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_340()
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
                                    value_341 = local_t2p_l40_8779ef86a9_265
                                    value_342 = value_341 == 41
                                    value_343 = value_342
                                    if value_342:
                                        value_344 = local_t2p_l39_f5e4bdac94_264
                                        value_345 = "nullable"
                                        value_346 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_345,))
                                        _stmt_stack[-1].append(value_346)
                                        value_347 = _storage._equal_e18b50ad06c684(value_344, value_346)
                                        value_343 = value_347
                                    if value_343:
                                        def value_348():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_348()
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
                                    value_349 = local_t2p_l40_8779ef86a9_265
                                    value_350 = value_349 == 41
                                    value_351 = value_350
                                    if value_350:
                                        value_352 = local_t2p_l39_f5e4bdac94_264
                                        value_353 = "default"
                                        value_354 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_353,))
                                        _stmt_stack[-1].append(value_354)
                                        value_355 = _storage._equal_e18b50ad06c684(value_352, value_354)
                                        value_351 = value_355
                                    if value_351:
                                        def value_356():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_356()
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
                                    value_357 = local_t2p_l40_8779ef86a9_265
                                    value_358 = value_357 == 41
                                    value_359 = value_358
                                    if value_358:
                                        value_360 = local_t2p_l39_f5e4bdac94_264
                                        value_361 = "prefault"
                                        value_362 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_361,))
                                        _stmt_stack[-1].append(value_362)
                                        value_363 = _storage._equal_e18b50ad06c684(value_360, value_362)
                                        value_359 = value_363
                                    if value_359:
                                        def value_364():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 11
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_364()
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
                                    value_365 = local_t2p_l40_8779ef86a9_265
                                    value_366 = value_365 == 41
                                    value_367 = value_366
                                    if value_366:
                                        value_368 = local_t2p_l39_f5e4bdac94_264
                                        value_369 = "catch"
                                        value_370 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_369,))
                                        _stmt_stack[-1].append(value_370)
                                        value_371 = _storage._equal_e18b50ad06c684(value_368, value_370)
                                        value_367 = value_371
                                    if value_367:
                                        def value_372():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 12
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_372()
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
                                    value_373 = local_t2p_l40_8779ef86a9_265
                                    value_374 = value_373 == 41
                                    value_375 = value_374
                                    if value_374:
                                        value_376 = local_t2p_l39_f5e4bdac94_264
                                        value_377 = "readonly"
                                        value_378 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_377,))
                                        _stmt_stack[-1].append(value_378)
                                        value_379 = _storage._equal_e18b50ad06c684(value_376, value_378)
                                        value_375 = value_379
                                    if value_375:
                                        def value_380():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 13
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_380()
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
                                    value_381 = local_t2p_l40_8779ef86a9_265
                                    value_382 = value_381 == 41
                                    value_383 = value_382
                                    if value_382:
                                        value_384 = local_t2p_l39_f5e4bdac94_264
                                        value_385 = "nonoptional"
                                        value_386 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_385,))
                                        _stmt_stack[-1].append(value_386)
                                        value_387 = _storage._equal_e18b50ad06c684(value_384, value_386)
                                        value_383 = value_387
                                    if value_383:
                                        def value_388():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 14
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_388()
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
                                    value_389 = local_t2p_l40_8779ef86a9_265
                                    value_390 = value_389 == 41
                                    value_391 = value_390
                                    if value_390:
                                        value_392 = local_t2p_l39_f5e4bdac94_264
                                        value_393 = "promise"
                                        value_394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_393,))
                                        _stmt_stack[-1].append(value_394)
                                        value_395 = _storage._equal_e18b50ad06c684(value_392, value_394)
                                        value_391 = value_395
                                    if value_391:
                                        def value_396():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 15
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_396()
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
                                    value_397 = local_t2p_l40_8779ef86a9_265
                                    value_398 = value_397 == 41
                                    value_399 = value_398
                                    if value_398:
                                        value_400 = local_t2p_l39_f5e4bdac94_264
                                        value_401 = "success"
                                        value_402 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_401,))
                                        _stmt_stack[-1].append(value_402)
                                        value_403 = _storage._equal_e18b50ad06c684(value_400, value_402)
                                        value_399 = value_403
                                    if value_399:
                                        def value_404():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 16
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_404()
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
                                    value_405 = local_t2p_l40_8779ef86a9_265
                                    value_406 = value_405 == 41
                                    value_407 = value_406
                                    if value_406:
                                        value_408 = local_t2p_l39_f5e4bdac94_264
                                        value_409 = "pipe"
                                        value_410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_409,))
                                        _stmt_stack[-1].append(value_410)
                                        value_411 = _storage._equal_e18b50ad06c684(value_408, value_410)
                                        value_407 = value_411
                                    if value_407:
                                        def value_412():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 17
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_412()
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
                                    value_413 = local_t2p_l40_8779ef86a9_265
                                    value_414 = value_413 == 41
                                    value_415 = value_414
                                    if value_414:
                                        value_416 = local_t2p_l39_f5e4bdac94_264
                                        value_417 = "function"
                                        value_418 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_417,))
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = _storage._equal_e18b50ad06c684(value_416, value_418)
                                        value_415 = value_419
                                    if value_415:
                                        def value_420():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_420()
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
                                    value_421 = local_t2p_l40_8779ef86a9_265
                                    value_422 = value_421 == 41
                                    value_423 = value_422
                                    if value_422:
                                        value_424 = local_t2p_l39_f5e4bdac94_264
                                        value_425 = "lazy"
                                        value_426 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_425,))
                                        _stmt_stack[-1].append(value_426)
                                        value_427 = _storage._equal_e18b50ad06c684(value_424, value_426)
                                        value_423 = value_427
                                    if value_423:
                                        def value_428():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 19
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_428()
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
                                    value_429 = local_t2p_l40_8779ef86a9_265
                                    value_430 = value_429 == 41
                                    value_431 = value_430
                                    if value_430:
                                        value_432 = local_t2p_l39_f5e4bdac94_264
                                        value_433 = "template_literal"
                                        value_434 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_433,))
                                        _stmt_stack[-1].append(value_434)
                                        value_435 = _storage._equal_e18b50ad06c684(value_432, value_434)
                                        value_431 = value_435
                                    if value_431:
                                        def value_436():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 20
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_436()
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
                                    value_437 = local_t2p_l40_8779ef86a9_265
                                    value_438 = value_437 == 41
                                    value_439 = value_438
                                    if value_438:
                                        value_440 = local_t2p_l39_f5e4bdac94_264
                                        value_441 = "string"
                                        value_442 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_441,))
                                        _stmt_stack[-1].append(value_442)
                                        value_443 = _storage._equal_e18b50ad06c684(value_440, value_442)
                                        value_439 = value_443
                                    if value_439:
                                        def value_444():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 21
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_444()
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
                                    value_445 = local_t2p_l40_8779ef86a9_265
                                    value_446 = value_445 == 41
                                    value_447 = value_446
                                    if value_446:
                                        value_448 = local_t2p_l39_f5e4bdac94_264
                                        value_449 = "number"
                                        value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                        _stmt_stack[-1].append(value_450)
                                        value_451 = _storage._equal_e18b50ad06c684(value_448, value_450)
                                        value_447 = value_451
                                    if value_447:
                                        def value_452():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 22
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_452()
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
                                    value_453 = local_t2p_l40_8779ef86a9_265
                                    value_454 = value_453 == 41
                                    value_455 = value_454
                                    if value_454:
                                        value_456 = local_t2p_l39_f5e4bdac94_264
                                        value_457 = "int"
                                        value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_457,))
                                        _stmt_stack[-1].append(value_458)
                                        value_459 = _storage._equal_e18b50ad06c684(value_456, value_458)
                                        value_455 = value_459
                                    if value_455:
                                        def value_460():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 23
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_460()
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
                                    value_461 = local_t2p_l40_8779ef86a9_265
                                    value_462 = value_461 == 41
                                    value_463 = value_462
                                    if value_462:
                                        value_464 = local_t2p_l39_f5e4bdac94_264
                                        value_465 = "boolean"
                                        value_466 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_465,))
                                        _stmt_stack[-1].append(value_466)
                                        value_467 = _storage._equal_e18b50ad06c684(value_464, value_466)
                                        value_463 = value_467
                                    if value_463:
                                        def value_468():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 24
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_468()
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
                                    value_469 = local_t2p_l40_8779ef86a9_265
                                    value_470 = value_469 == 41
                                    value_471 = value_470
                                    if value_470:
                                        value_472 = local_t2p_l39_f5e4bdac94_264
                                        value_473 = "bigint"
                                        value_474 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_473,))
                                        _stmt_stack[-1].append(value_474)
                                        value_475 = _storage._equal_e18b50ad06c684(value_472, value_474)
                                        value_471 = value_475
                                    if value_471:
                                        def value_476():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_476()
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
                                    value_477 = local_t2p_l40_8779ef86a9_265
                                    value_478 = value_477 == 41
                                    value_479 = value_478
                                    if value_478:
                                        value_480 = local_t2p_l39_f5e4bdac94_264
                                        value_481 = "symbol"
                                        value_482 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_481,))
                                        _stmt_stack[-1].append(value_482)
                                        value_483 = _storage._equal_e18b50ad06c684(value_480, value_482)
                                        value_479 = value_483
                                    if value_479:
                                        def value_484():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 26
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_484()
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
                                    value_485 = local_t2p_l40_8779ef86a9_265
                                    value_486 = value_485 == 41
                                    value_487 = value_486
                                    if value_486:
                                        value_488 = local_t2p_l39_f5e4bdac94_264
                                        value_489 = "undefined"
                                        value_490 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_489,))
                                        _stmt_stack[-1].append(value_490)
                                        value_491 = _storage._equal_e18b50ad06c684(value_488, value_490)
                                        value_487 = value_491
                                    if value_487:
                                        def value_492():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_492()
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
                                    value_493 = local_t2p_l40_8779ef86a9_265
                                    value_494 = value_493 == 41
                                    value_495 = value_494
                                    if value_494:
                                        value_496 = local_t2p_l39_f5e4bdac94_264
                                        value_497 = "null"
                                        value_498 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_497,))
                                        _stmt_stack[-1].append(value_498)
                                        value_499 = _storage._equal_e18b50ad06c684(value_496, value_498)
                                        value_495 = value_499
                                    if value_495:
                                        def value_500():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 28
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_500()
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
                                    value_501 = local_t2p_l40_8779ef86a9_265
                                    value_502 = value_501 == 41
                                    value_503 = value_502
                                    if value_502:
                                        value_504 = local_t2p_l39_f5e4bdac94_264
                                        value_505 = "void"
                                        value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_505,))
                                        _stmt_stack[-1].append(value_506)
                                        value_507 = _storage._equal_e18b50ad06c684(value_504, value_506)
                                        value_503 = value_507
                                    if value_503:
                                        def value_508():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 29
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_508()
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
                                    value_509 = local_t2p_l40_8779ef86a9_265
                                    value_510 = value_509 == 41
                                    value_511 = value_510
                                    if value_510:
                                        value_512 = local_t2p_l39_f5e4bdac94_264
                                        value_513 = "never"
                                        value_514 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_513,))
                                        _stmt_stack[-1].append(value_514)
                                        value_515 = _storage._equal_e18b50ad06c684(value_512, value_514)
                                        value_511 = value_515
                                    if value_511:
                                        def value_516():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 30
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_516()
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
                                    value_517 = local_t2p_l40_8779ef86a9_265
                                    value_518 = value_517 == 41
                                    value_519 = value_518
                                    if value_518:
                                        value_520 = local_t2p_l39_f5e4bdac94_264
                                        value_521 = "any"
                                        value_522 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_521,))
                                        _stmt_stack[-1].append(value_522)
                                        value_523 = _storage._equal_e18b50ad06c684(value_520, value_522)
                                        value_519 = value_523
                                    if value_519:
                                        def value_524():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 31
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_524()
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
                                    value_525 = local_t2p_l40_8779ef86a9_265
                                    value_526 = value_525 == 41
                                    value_527 = value_526
                                    if value_526:
                                        value_528 = local_t2p_l39_f5e4bdac94_264
                                        value_529 = "unknown"
                                        value_530 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_529,))
                                        _stmt_stack[-1].append(value_530)
                                        value_531 = _storage._equal_e18b50ad06c684(value_528, value_530)
                                        value_527 = value_531
                                    if value_527:
                                        def value_532():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 32
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_532()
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
                                    value_533 = local_t2p_l40_8779ef86a9_265
                                    value_534 = value_533 == 41
                                    value_535 = value_534
                                    if value_534:
                                        value_536 = local_t2p_l39_f5e4bdac94_264
                                        value_537 = "date"
                                        value_538 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_537,))
                                        _stmt_stack[-1].append(value_538)
                                        value_539 = _storage._equal_e18b50ad06c684(value_536, value_538)
                                        value_535 = value_539
                                    if value_535:
                                        def value_540():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_540()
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
                                    value_541 = local_t2p_l40_8779ef86a9_265
                                    value_542 = value_541 == 41
                                    value_543 = value_542
                                    if value_542:
                                        value_544 = local_t2p_l39_f5e4bdac94_264
                                        value_545 = "nan"
                                        value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_545,))
                                        _stmt_stack[-1].append(value_546)
                                        value_547 = _storage._equal_e18b50ad06c684(value_544, value_546)
                                        value_543 = value_547
                                    if value_543:
                                        def value_548():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_548()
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
                                    value_549 = local_t2p_l40_8779ef86a9_265
                                    value_550 = value_549 == 41
                                    value_551 = value_550
                                    if value_550:
                                        value_552 = local_t2p_l39_f5e4bdac94_264
                                        value_553 = "enum"
                                        value_554 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_553,))
                                        _stmt_stack[-1].append(value_554)
                                        value_555 = _storage._equal_e18b50ad06c684(value_552, value_554)
                                        value_551 = value_555
                                    if value_551:
                                        def value_556():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_556()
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
                                    value_557 = local_t2p_l40_8779ef86a9_265
                                    value_558 = value_557 == 41
                                    value_559 = value_558
                                    if value_558:
                                        value_560 = local_t2p_l39_f5e4bdac94_264
                                        value_561 = "literal"
                                        value_562 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_561,))
                                        _stmt_stack[-1].append(value_562)
                                        value_563 = _storage._equal_e18b50ad06c684(value_560, value_562)
                                        value_559 = value_563
                                    if value_559:
                                        def value_564():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 36
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_564()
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
                                    value_565 = local_t2p_l40_8779ef86a9_265
                                    value_566 = value_565 == 41
                                    value_567 = value_566
                                    if value_566:
                                        value_568 = local_t2p_l39_f5e4bdac94_264
                                        value_569 = "file"
                                        value_570 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_569,))
                                        _stmt_stack[-1].append(value_570)
                                        value_571 = _storage._equal_e18b50ad06c684(value_568, value_570)
                                        value_567 = value_571
                                    if value_567:
                                        def value_572():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 37
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_572()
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
                                    value_573 = local_t2p_l40_8779ef86a9_265
                                    value_574 = value_573 == 41
                                    value_575 = value_574
                                    if value_574:
                                        value_576 = local_t2p_l39_f5e4bdac94_264
                                        value_577 = "transform"
                                        value_578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_577,))
                                        _stmt_stack[-1].append(value_578)
                                        value_579 = _storage._equal_e18b50ad06c684(value_576, value_578)
                                        value_575 = value_579
                                    if value_575:
                                        def value_580():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 38
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_580()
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
                                    value_581 = local_t2p_l40_8779ef86a9_265
                                    value_582 = value_581 == 41
                                    value_583 = value_582
                                    if value_582:
                                        value_584 = local_t2p_l39_f5e4bdac94_264
                                        value_585 = "custom"
                                        value_586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_585,))
                                        _stmt_stack[-1].append(value_586)
                                        value_587 = _storage._equal_e18b50ad06c684(value_584, value_586)
                                        value_583 = value_587
                                    if value_583:
                                        def value_588():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 39
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_588()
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
                                    value_589 = local_t2p_l40_8779ef86a9_265
                                    value_590 = value_589 == 41
                                    if value_590:
                                        def value_591():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            try:
                                                local_t2p_l40_8779ef86a9_265 = 40
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_591()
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
                                    value_592 = local_t2p_l40_8779ef86a9_265
                                    value_593 = value_592 <= 0
                                    if value_593:
                                        def value_594():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_595 = _Cell("raw")
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = _Cell(False)
                                                        _stmt_stack[-1].append(value_596)
                                                        value_597 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_595, value_596)
                                                        _stmt_stack[-1].append(value_597)
                                                        local_t2p_l41_2e65edf862_597 = value_597
                                                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_597)
                                                    with _roots.heap.statement_context:
                                                        value_599 = local_t2p_l41_2e65edf862_597
                                                        value_600 = _Cell(value_599)
                                                        _stmt_stack[-1].append(value_600)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_601 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                _stmt_stack[-1].append(value_601)
                                                                value_602 = _Cell(value_601)
                                                                _stmt_stack[-1].append(value_602)
                                                                value_603 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_602)
                                                                _stmt_stack[-1].append(value_603)
                                                                local_t2p_l42_cf6373f4d7_603 = value_603
                                                                _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_603)
                                                            with _roots.heap.statement_context:
                                                                value_605 = local_t2p_l42_cf6373f4d7_603
                                                                value_606 = _Cell(value_605)
                                                                _stmt_stack[-1].append(value_606)
                                                                value_607 = "rawShape"
                                                                value_608 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_607,))
                                                                _stmt_stack[-1].append(value_608)
                                                                value_609 = _Cell(value_608)
                                                                _stmt_stack[-1].append(value_609)
                                                                value_610 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_606, value_609)
                                                                _stmt_stack[-1].append(value_610)
                                                                local_t2p_l43_afdf41e8b9_610 = value_610
                                                                _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_610)
                                                            with _roots.heap.statement_context:
                                                                value_612 = local_t2p_l42_cf6373f4d7_603
                                                                value_613 = _Cell(value_612)
                                                                _stmt_stack[-1].append(value_613)
                                                                value_614 = local_t2p_l43_afdf41e8b9_610
                                                                value_615 = _Cell(value_614)
                                                                _stmt_stack[-1].append(value_615)
                                                                value_616 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_613, value_615)
                                                                _stmt_stack[-1].append(value_616)
                                                                local_t2p_l44_98e87f3811_616 = value_616
                                                                _roots.scopes[-1].append(local_t2p_l44_98e87f3811_616)
                                                            value_618 = local_t2p_l44_98e87f3811_616
                                                            value_619 = _Cell(value_618)
                                                            _stmt_stack[-1].append(value_619)
                                                            value_620 = local_t2p_l42_cf6373f4d7_603
                                                            value_621 = _Cell(value_620)
                                                            _stmt_stack[-1].append(value_621)
                                                            value_622 = local_t2p_l43_afdf41e8b9_610
                                                            value_623 = _Cell(value_622)
                                                            _stmt_stack[-1].append(value_623)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_624 = local_t2p_l25_e68f9c066f_29.get()
                                                                    _stmt_stack[-1].append(value_624)
                                                                    value_625 = _Cell(value_624)
                                                                    _stmt_stack[-1].append(value_625)
                                                                    value_626 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_625)
                                                                    _stmt_stack[-1].append(value_626)
                                                                    value_627 = _Cell(value_626)
                                                                    _stmt_stack[-1].append(value_627)
                                                                    value_628 = _roots.keep(_Vector([value_627], 1))
                                                                    local_t2p_l45_43479e4ff3_628 = _roots.bind(_Cell(value_628))
                                                                value_630 = _roots.keep(local_t2p_l45_43479e4ff3_628)
                                                                value_631 = value_630
                                                            value_632 = _Cell(value_631)
                                                            _stmt_stack[-1].append(value_632)
                                                            value_633 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_619, value_621, value_623, value_632)
                                                            _stmt_stack[-1].append(value_633)
                                                            value_634 = value_633
                                                        value_635 = _Cell(value_634)
                                                        _stmt_stack[-1].append(value_635)
                                                        value_636 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_600, value_635)
                                                    with _roots.heap.statement_context:
                                                        value_637 = local_t2p_l24_80c640f929_25.get()
                                                        _stmt_stack[-1].append(value_637)
                                                        value_638 = _Cell(value_637)
                                                        _stmt_stack[-1].append(value_638)
                                                        value_639 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_638)
                                                        _stmt_stack[-1].append(value_639)
                                                        value_640 = _Cell(value_639)
                                                        _stmt_stack[-1].append(value_640)
                                                        value_641 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_641)
                                                        value_642 = _Cell(value_641)
                                                        _stmt_stack[-1].append(value_642)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_643 = local_t2p_l41_2e65edf862_597
                                                                value_644 = _Cell(value_643)
                                                                _stmt_stack[-1].append(value_644)
                                                                value_645 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_644)
                                                                _stmt_stack[-1].append(value_645)
                                                                value_646 = _Cell(value_645)
                                                                _stmt_stack[-1].append(value_646)
                                                                value_647 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_646)
                                                                if value_647:
                                                                    value_649 = local_t2p_l23_70c7383ef8_21.get()
                                                                    _stmt_stack[-1].append(value_649)
                                                                    value_650 = _Cell(value_649)
                                                                    _stmt_stack[-1].append(value_650)
                                                                    value_651 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_650)
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_652 = _Cell(value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_653)
                                                                    value_654 = _Cell(value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_655 = local_t2p_l41_2e65edf862_597
                                                                            value_656 = _Cell(value_655)
                                                                            _stmt_stack[-1].append(value_656)
                                                                            value_657 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_656)
                                                                            _stmt_stack[-1].append(value_657)
                                                                            value_658 = _Cell(value_657)
                                                                            _stmt_stack[-1].append(value_658)
                                                                            value_659 = True
                                                                            value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_659,))
                                                                            _stmt_stack[-1].append(value_660)
                                                                            value_661 = _Cell(value_660)
                                                                            _stmt_stack[-1].append(value_661)
                                                                            value_662 = _roots.keep(_Vector([value_658, value_661], 2))
                                                                            local_t2p_l46_1d7e83e9bb_662 = _roots.bind(_Cell(value_662))
                                                                        value_664 = _roots.keep(local_t2p_l46_1d7e83e9bb_662)
                                                                        value_665 = value_664
                                                                    value_666 = _Cell(value_665)
                                                                    _stmt_stack[-1].append(value_666)
                                                                    value_667 = _Cell("shape")
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_652, value_654, value_666, value_667, value_668)
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_648 = value_669
                                                                else:
                                                                    value_670 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d.get()
                                                                    _stmt_stack[-1].append(value_670)
                                                                    value_671 = _Cell(value_670)
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = _Cell("ASSUMED")
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_671, value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_648 = value_673
                                                                value_674 = _Cell(value_648)
                                                                _stmt_stack[-1].append(value_674)
                                                                value_675 = _roots.keep(_Vector([value_674], 1))
                                                                local_t2p_l47_e24738c294_675 = _roots.bind(_Cell(value_675))
                                                            value_677 = _roots.keep(local_t2p_l47_e24738c294_675)
                                                            value_678 = value_677
                                                        value_679 = _Cell(value_678)
                                                        _stmt_stack[-1].append(value_679)
                                                        value_680 = _Cell("merge")
                                                        _stmt_stack[-1].append(value_680)
                                                        value_681 = _Cell(True)
                                                        _stmt_stack[-1].append(value_681)
                                                        value_682 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_640, value_642, value_679, value_680, value_681)
                                                        _stmt_stack[-1].append(value_682)
                                                    with _roots.heap.statement_context:
                                                        value_683 = local_t2p_l22_ac72df1520_17.get()
                                                        _stmt_stack[-1].append(value_683)
                                                        value_684 = _Cell(value_683)
                                                        _stmt_stack[-1].append(value_684)
                                                        value_685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_684)
                                                        _stmt_stack[-1].append(value_685)
                                                        value_686 = _Cell(value_685)
                                                        _stmt_stack[-1].append(value_686)
                                                        value_687 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_687)
                                                        value_688 = _Cell(value_687)
                                                        _stmt_stack[-1].append(value_688)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_689 = local_t2p_l25_e68f9c066f_29.get()
                                                                _stmt_stack[-1].append(value_689)
                                                                value_690 = _Cell(value_689)
                                                                _stmt_stack[-1].append(value_690)
                                                                value_691 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_690)
                                                                _stmt_stack[-1].append(value_691)
                                                                value_692 = _Cell(value_691)
                                                                _stmt_stack[-1].append(value_692)
                                                                value_693 = _Cell("catchall")
                                                                _stmt_stack[-1].append(value_693)
                                                                value_694 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_692, value_693)
                                                                _stmt_stack[-1].append(value_694)
                                                                value_695 = _Cell(value_694)
                                                                _stmt_stack[-1].append(value_695)
                                                                value_696 = _roots.keep(_Vector([value_695], 1))
                                                                local_t2p_l48_6e13c3f6c3_696 = _roots.bind(_Cell(value_696))
                                                            value_698 = _roots.keep(local_t2p_l48_6e13c3f6c3_696)
                                                            value_699 = value_698
                                                        value_700 = _Cell(value_699)
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell("check")
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = _Cell(True)
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_686, value_688, value_700, value_701, value_702)
                                                        _stmt_stack[-1].append(value_703)
                                                    with _roots.heap.statement_context:
                                                        value_704 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                        _stmt_stack[-1].append(value_704)
                                                        raise _Thrown("_exception_55d266cb52e392", value_704, True)
                                        value_594()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_705 = local_t2p_l40_8779ef86a9_265
                                    value_706 = value_705 <= 1
                                    if value_706:
                                        def value_707():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_708 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_708)
                                                value_709 = _Cell(value_708)
                                                _stmt_stack[-1].append(value_709)
                                                value_710 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_709)
                                                _stmt_stack[-1].append(value_710)
                                                value_711 = _Cell(value_710)
                                                _stmt_stack[-1].append(value_711)
                                                value_712 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_712)
                                                value_713 = _Cell(value_712)
                                                _stmt_stack[-1].append(value_713)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_714 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_714)
                                                        value_715 = _Cell(value_714)
                                                        _stmt_stack[-1].append(value_715)
                                                        value_716 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_715)
                                                        _stmt_stack[-1].append(value_716)
                                                        value_717 = _Cell(value_716)
                                                        _stmt_stack[-1].append(value_717)
                                                        value_718 = _Cell("element")
                                                        _stmt_stack[-1].append(value_718)
                                                        value_719 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_717, value_718)
                                                        _stmt_stack[-1].append(value_719)
                                                        value_720 = _Cell(value_719)
                                                        _stmt_stack[-1].append(value_720)
                                                        value_721 = _roots.keep(_Vector([value_720], 1))
                                                        local_t2p_l49_dfa465f779_721 = _roots.bind(_Cell(value_721))
                                                    value_723 = _roots.keep(local_t2p_l49_dfa465f779_721)
                                                    value_724 = value_723
                                                value_725 = _Cell(value_724)
                                                _stmt_stack[-1].append(value_725)
                                                value_726 = _Cell("check")
                                                _stmt_stack[-1].append(value_726)
                                                value_727 = _Cell(True)
                                                _stmt_stack[-1].append(value_727)
                                                value_728 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_711, value_713, value_725, value_726, value_727)
                                                _stmt_stack[-1].append(value_728)
                                            _stmt_stack.append([])
                                            try:
                                                value_729 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_729)
                                                raise _Thrown("_exception_55d266cb52e392", value_729, True)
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
                                        value_707()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_730 = local_t2p_l40_8779ef86a9_265
                                    value_731 = value_730 <= 2
                                    if value_731:
                                        def value_732():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_733 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_733)
                                                        value_734 = _Cell(value_733)
                                                        _stmt_stack[-1].append(value_734)
                                                        value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_734)
                                                        _stmt_stack[-1].append(value_735)
                                                        value_736 = _Cell(value_735)
                                                        _stmt_stack[-1].append(value_736)
                                                        value_737 = _Cell("items")
                                                        _stmt_stack[-1].append(value_737)
                                                        value_738 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_736, value_737)
                                                        _stmt_stack[-1].append(value_738)
                                                        value_739 = _Cell(value_738)
                                                        _stmt_stack[-1].append(value_739)
                                                        value_740 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_739)
                                                        _stmt_stack[-1].append(value_740)
                                                        local_t2p_l50_a93244f920_740 = _roots.bind(_Cell(value_740))
                                                    with _roots.heap.statement_context:
                                                        value_742 = local_t2p_l50_a93244f920_740.get()
                                                        _stmt_stack[-1].append(value_742)
                                                        value_743 = _Cell(value_742)
                                                        _stmt_stack[-1].append(value_743)
                                                        value_744 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_744)
                                                        value_745 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_743, value_744)
                                                        local_t2p_l51_495981ac44_745 = value_745
                                                    with _roots.heap.statement_context:
                                                        value_747 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_749 = local_t2p_l51_495981ac44_745
                                                                            value_750 = value_749 >= 0.0
                                                                            value_751 = value_750
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_751:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_752 = local_t2p_l50_a93244f920_740.get()
                                                                                    _stmt_stack[-1].append(value_752)
                                                                                    value_753 = _Cell(value_752)
                                                                                    _stmt_stack[-1].append(value_753)
                                                                                    value_754 = local_t2p_l51_495981ac44_745
                                                                                    value_755 = _Cell(value_754)
                                                                                    _stmt_stack[-1].append(value_755)
                                                                                    value_756 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_753, value_755)
                                                                                    _stmt_stack[-1].append(value_756)
                                                                                    local_t2p_l52_4223434bf1_756 = _roots.bind(_Cell(value_756))
                                                                                with _roots.heap.statement_context:
                                                                                    value_758 = local_t2p_l22_ac72df1520_17.get()
                                                                                    _stmt_stack[-1].append(value_758)
                                                                                    value_759 = _Cell(value_758)
                                                                                    _stmt_stack[-1].append(value_759)
                                                                                    value_760 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_759)
                                                                                    _stmt_stack[-1].append(value_760)
                                                                                    value_761 = _Cell(value_760)
                                                                                    _stmt_stack[-1].append(value_761)
                                                                                    value_762 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_762)
                                                                                    value_763 = _Cell(value_762)
                                                                                    _stmt_stack[-1].append(value_763)
                                                                                    def value_764():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l51_495981ac44_745
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_765 = local_t2p_l52_4223434bf1_756.get()
                                                                                                value_766 = _Cell(value_765)
                                                                                                value_767 = _Vector([value_766], 1)
                                                                                                local_t2p_l53_5fc9cb59f5_767 = _roots.bind(_Cell(value_767))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_769 = _roots.keep(local_t2p_l53_5fc9cb59f5_767)
                                                                                            value_770 = value_769
                                                                                        return value_770
                                                                                    value_771 = _roots.keep(value_764())
                                                                                    value_772 = _Cell(value_771)
                                                                                    _stmt_stack[-1].append(value_772)
                                                                                    value_773 = _Cell("check")
                                                                                    _stmt_stack[-1].append(value_773)
                                                                                    value_774 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_774)
                                                                                    value_775 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_761, value_763, value_772, value_773, value_774)
                                                                                    _stmt_stack[-1].append(value_775)
                                                                        except _Continue:
                                                                            pass
                                                                        except _Break:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_776 = local_t2p_l50_a93244f920_740.get()
                                                                                _stmt_stack[-1].append(value_776)
                                                                                value_777 = _Cell(value_776)
                                                                                _stmt_stack[-1].append(value_777)
                                                                                value_778 = local_t2p_l51_495981ac44_745
                                                                                value_779 = value_778 + 1.0
                                                                                value_780 = _Cell(value_779)
                                                                                _stmt_stack[-1].append(value_780)
                                                                                value_781 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_777, value_780)
                                                                                local_t2p_l51_495981ac44_745 = value_781
                                                                        except _Continue:
                                                                            continue
                                                                        except _Break:
                                                                            break
                                                            except _Thrown as value_748:
                                                                if value_748.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l54_0591951947_781 = _roots.bind(_Cell(value_748.value))
                                                                        with _roots.heap.statement_context:
                                                                            value_783 = None
                                                                            try:
                                                                                try:
                                                                                    def value_785():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l51_495981ac44_745
                                                                                        with _roots.heap.statement_context:
                                                                                            value_786 = local_t2p_l50_a93244f920_740.get()
                                                                                            _stmt_stack[-1].append(value_786)
                                                                                            value_787 = _Cell(value_786)
                                                                                            _stmt_stack[-1].append(value_787)
                                                                                            value_788 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_787)
                                                                                    value_785()
                                                                                except _Thrown as value_784:
                                                                                    if value_784.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l55_88de113ff7_788 = _roots.bind(_Cell(value_784.value))
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_784:
                                                                                value_783 = value_784
                                                                            if not isinstance(value_783, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_783):
                                                                                        pass
                                                                                except BaseException as value_784:
                                                                                    value_783 = value_784
                                                                            if value_783 is not None:
                                                                                raise value_783
                                                                        with _roots.heap.statement_context:
                                                                            value_790 = local_t2p_l54_0591951947_781.get()
                                                                            _stmt_stack[-1].append(value_790)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_790, True)
                                                                else:
                                                                    raise
                                                        except BaseException as value_748:
                                                            value_747 = value_748
                                                        if not isinstance(value_747, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_747):
                                                                    with _roots.heap.statement_context:
                                                                        value_791 = local_t2p_l50_a93244f920_740.get()
                                                                        _stmt_stack[-1].append(value_791)
                                                                        value_792 = _Cell(value_791)
                                                                        _stmt_stack[-1].append(value_792)
                                                                        value_793 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_792)
                                                            except BaseException as value_748:
                                                                value_747 = value_748
                                                        if value_747 is not None:
                                                            raise value_747
                                            with _roots.heap.statement_context:
                                                value_794 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_794)
                                                value_795 = _Cell(value_794)
                                                _stmt_stack[-1].append(value_795)
                                                value_796 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_795)
                                                _stmt_stack[-1].append(value_796)
                                                value_797 = _Cell(value_796)
                                                _stmt_stack[-1].append(value_797)
                                                value_798 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_798)
                                                value_799 = _Cell(value_798)
                                                _stmt_stack[-1].append(value_799)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_800 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_800)
                                                        value_801 = _Cell(value_800)
                                                        _stmt_stack[-1].append(value_801)
                                                        value_802 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_801)
                                                        _stmt_stack[-1].append(value_802)
                                                        value_803 = _Cell(value_802)
                                                        _stmt_stack[-1].append(value_803)
                                                        value_804 = _Cell("rest")
                                                        _stmt_stack[-1].append(value_804)
                                                        value_805 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_803, value_804)
                                                        _stmt_stack[-1].append(value_805)
                                                        value_806 = _Cell(value_805)
                                                        _stmt_stack[-1].append(value_806)
                                                        value_807 = _roots.keep(_Vector([value_806], 1))
                                                        local_t2p_l56_3eec12e389_807 = _roots.bind(_Cell(value_807))
                                                    value_809 = _roots.keep(local_t2p_l56_3eec12e389_807)
                                                    value_810 = value_809
                                                value_811 = _Cell(value_810)
                                                _stmt_stack[-1].append(value_811)
                                                value_812 = _Cell("check")
                                                _stmt_stack[-1].append(value_812)
                                                value_813 = _Cell(True)
                                                _stmt_stack[-1].append(value_813)
                                                value_814 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_797, value_799, value_811, value_812, value_813)
                                                _stmt_stack[-1].append(value_814)
                                            _stmt_stack.append([])
                                            try:
                                                value_815 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_815)
                                                raise _Thrown("_exception_55d266cb52e392", value_815, True)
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
                                        value_732()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_816 = local_t2p_l40_8779ef86a9_265
                                    value_817 = value_816 <= 3
                                    if value_817:
                                        pass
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
                                    value_818 = local_t2p_l40_8779ef86a9_265
                                    value_819 = value_818 <= 4
                                    if value_819:
                                        def value_820():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_821 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_821)
                                                value_822 = _Cell(value_821)
                                                _stmt_stack[-1].append(value_822)
                                                value_823 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_822)
                                                _stmt_stack[-1].append(value_823)
                                                value_824 = _Cell(value_823)
                                                _stmt_stack[-1].append(value_824)
                                                value_825 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_825)
                                                value_826 = _Cell(value_825)
                                                _stmt_stack[-1].append(value_826)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_827 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_827)
                                                        value_828 = _Cell(value_827)
                                                        _stmt_stack[-1].append(value_828)
                                                        value_829 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_828)
                                                        _stmt_stack[-1].append(value_829)
                                                        value_830 = _Cell(value_829)
                                                        _stmt_stack[-1].append(value_830)
                                                        value_831 = _Cell("keyType")
                                                        _stmt_stack[-1].append(value_831)
                                                        value_832 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_830, value_831)
                                                        _stmt_stack[-1].append(value_832)
                                                        value_833 = _Cell(value_832)
                                                        _stmt_stack[-1].append(value_833)
                                                        value_834 = _roots.keep(_Vector([value_833], 1))
                                                        local_t2p_l57_b6d032597d_834 = _roots.bind(_Cell(value_834))
                                                    value_836 = _roots.keep(local_t2p_l57_b6d032597d_834)
                                                    value_837 = value_836
                                                value_838 = _Cell(value_837)
                                                _stmt_stack[-1].append(value_838)
                                                value_839 = _Cell("check")
                                                _stmt_stack[-1].append(value_839)
                                                value_840 = _Cell(True)
                                                _stmt_stack[-1].append(value_840)
                                                value_841 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_824, value_826, value_838, value_839, value_840)
                                                _stmt_stack[-1].append(value_841)
                                            with _roots.heap.statement_context:
                                                value_842 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_842)
                                                value_843 = _Cell(value_842)
                                                _stmt_stack[-1].append(value_843)
                                                value_844 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_843)
                                                _stmt_stack[-1].append(value_844)
                                                value_845 = _Cell(value_844)
                                                _stmt_stack[-1].append(value_845)
                                                value_846 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_846)
                                                value_847 = _Cell(value_846)
                                                _stmt_stack[-1].append(value_847)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_848 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_848)
                                                        value_849 = _Cell(value_848)
                                                        _stmt_stack[-1].append(value_849)
                                                        value_850 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_849)
                                                        _stmt_stack[-1].append(value_850)
                                                        value_851 = _Cell(value_850)
                                                        _stmt_stack[-1].append(value_851)
                                                        value_852 = _Cell("valueType")
                                                        _stmt_stack[-1].append(value_852)
                                                        value_853 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_851, value_852)
                                                        _stmt_stack[-1].append(value_853)
                                                        value_854 = _Cell(value_853)
                                                        _stmt_stack[-1].append(value_854)
                                                        value_855 = _roots.keep(_Vector([value_854], 1))
                                                        local_t2p_l58_6c79e4146d_855 = _roots.bind(_Cell(value_855))
                                                    value_857 = _roots.keep(local_t2p_l58_6c79e4146d_855)
                                                    value_858 = value_857
                                                value_859 = _Cell(value_858)
                                                _stmt_stack[-1].append(value_859)
                                                value_860 = _Cell("check")
                                                _stmt_stack[-1].append(value_860)
                                                value_861 = _Cell(True)
                                                _stmt_stack[-1].append(value_861)
                                                value_862 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_845, value_847, value_859, value_860, value_861)
                                                _stmt_stack[-1].append(value_862)
                                            _stmt_stack.append([])
                                            try:
                                                value_863 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_863)
                                                raise _Thrown("_exception_55d266cb52e392", value_863, True)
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
                                        value_820()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_864 = local_t2p_l40_8779ef86a9_265
                                    value_865 = value_864 <= 5
                                    if value_865:
                                        def value_866():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_867 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_867)
                                                value_868 = _Cell(value_867)
                                                _stmt_stack[-1].append(value_868)
                                                value_869 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_868)
                                                _stmt_stack[-1].append(value_869)
                                                value_870 = _Cell(value_869)
                                                _stmt_stack[-1].append(value_870)
                                                value_871 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_871)
                                                value_872 = _Cell(value_871)
                                                _stmt_stack[-1].append(value_872)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_873 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_873)
                                                        value_874 = _Cell(value_873)
                                                        _stmt_stack[-1].append(value_874)
                                                        value_875 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_874)
                                                        _stmt_stack[-1].append(value_875)
                                                        value_876 = _Cell(value_875)
                                                        _stmt_stack[-1].append(value_876)
                                                        value_877 = _Cell("valueType")
                                                        _stmt_stack[-1].append(value_877)
                                                        value_878 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_876, value_877)
                                                        _stmt_stack[-1].append(value_878)
                                                        value_879 = _Cell(value_878)
                                                        _stmt_stack[-1].append(value_879)
                                                        value_880 = _roots.keep(_Vector([value_879], 1))
                                                        local_t2p_l59_1390630493_880 = _roots.bind(_Cell(value_880))
                                                    value_882 = _roots.keep(local_t2p_l59_1390630493_880)
                                                    value_883 = value_882
                                                value_884 = _Cell(value_883)
                                                _stmt_stack[-1].append(value_884)
                                                value_885 = _Cell("check")
                                                _stmt_stack[-1].append(value_885)
                                                value_886 = _Cell(True)
                                                _stmt_stack[-1].append(value_886)
                                                value_887 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_870, value_872, value_884, value_885, value_886)
                                                _stmt_stack[-1].append(value_887)
                                            _stmt_stack.append([])
                                            try:
                                                value_888 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_888)
                                                raise _Thrown("_exception_55d266cb52e392", value_888, True)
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
                                        value_866()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_889 = local_t2p_l40_8779ef86a9_265
                                    value_890 = value_889 <= 6
                                    if value_890:
                                        def value_891():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_892 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_892)
                                                        value_893 = _Cell(value_892)
                                                        _stmt_stack[-1].append(value_893)
                                                        value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_893)
                                                        _stmt_stack[-1].append(value_894)
                                                        value_895 = _Cell(value_894)
                                                        _stmt_stack[-1].append(value_895)
                                                        value_896 = _Cell("options")
                                                        _stmt_stack[-1].append(value_896)
                                                        value_897 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_895, value_896)
                                                        _stmt_stack[-1].append(value_897)
                                                        value_898 = _Cell(value_897)
                                                        _stmt_stack[-1].append(value_898)
                                                        value_899 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_898)
                                                        _stmt_stack[-1].append(value_899)
                                                        local_t2p_l60_9f8a8b22eb_899 = _roots.bind(_Cell(value_899))
                                                    with _roots.heap.statement_context:
                                                        value_901 = local_t2p_l60_9f8a8b22eb_899.get()
                                                        _stmt_stack[-1].append(value_901)
                                                        value_902 = _Cell(value_901)
                                                        _stmt_stack[-1].append(value_902)
                                                        value_903 = _Cell(0.0)
                                                        _stmt_stack[-1].append(value_903)
                                                        value_904 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_902, value_903)
                                                        local_t2p_l61_2f58a2b6a6_904 = value_904
                                                    with _roots.heap.statement_context:
                                                        value_906 = None
                                                        try:
                                                            try:
                                                                with _roots.heap.statement_context:
                                                                    while True:
                                                                        try:
                                                                            value_908 = local_t2p_l61_2f58a2b6a6_904
                                                                            value_909 = value_908 >= 0.0
                                                                            value_910 = value_909
                                                                        finally:
                                                                            if _stmt_heap.tables:
                                                                                _stmt_heap.work += 1
                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                    _stmt_heap.collect()
                                                                        if not value_910:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_911 = local_t2p_l60_9f8a8b22eb_899.get()
                                                                                    _stmt_stack[-1].append(value_911)
                                                                                    value_912 = _Cell(value_911)
                                                                                    _stmt_stack[-1].append(value_912)
                                                                                    value_913 = local_t2p_l61_2f58a2b6a6_904
                                                                                    value_914 = _Cell(value_913)
                                                                                    _stmt_stack[-1].append(value_914)
                                                                                    value_915 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_912, value_914)
                                                                                    _stmt_stack[-1].append(value_915)
                                                                                    local_t2p_l62_b3013a9588_915 = _roots.bind(_Cell(value_915))
                                                                                with _roots.heap.statement_context:
                                                                                    value_917 = local_t2p_l22_ac72df1520_17.get()
                                                                                    _stmt_stack[-1].append(value_917)
                                                                                    value_918 = _Cell(value_917)
                                                                                    _stmt_stack[-1].append(value_918)
                                                                                    value_919 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_918)
                                                                                    _stmt_stack[-1].append(value_919)
                                                                                    value_920 = _Cell(value_919)
                                                                                    _stmt_stack[-1].append(value_920)
                                                                                    value_921 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_921)
                                                                                    value_922 = _Cell(value_921)
                                                                                    _stmt_stack[-1].append(value_922)
                                                                                    def value_923():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l61_2f58a2b6a6_904
                                                                                        with _roots.heap.scope_context:
                                                                                            try:
                                                                                                value_924 = local_t2p_l62_b3013a9588_915.get()
                                                                                                value_925 = _Cell(value_924)
                                                                                                value_926 = _Vector([value_925], 1)
                                                                                                local_t2p_l63_db453540ac_926 = _roots.bind(_Cell(value_926))
                                                                                            finally:
                                                                                                if _stmt_heap.tables:
                                                                                                    _stmt_heap.work += 1
                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                        _stmt_heap.collect()
                                                                                            value_928 = _roots.keep(local_t2p_l63_db453540ac_926)
                                                                                            value_929 = value_928
                                                                                        return value_929
                                                                                    value_930 = _roots.keep(value_923())
                                                                                    value_931 = _Cell(value_930)
                                                                                    _stmt_stack[-1].append(value_931)
                                                                                    value_932 = _Cell("check")
                                                                                    _stmt_stack[-1].append(value_932)
                                                                                    value_933 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_933)
                                                                                    value_934 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_920, value_922, value_931, value_932, value_933)
                                                                                    _stmt_stack[-1].append(value_934)
                                                                        except _Continue:
                                                                            pass
                                                                        except _Break:
                                                                            break
                                                                        try:
                                                                            with _roots.heap.statement_context:
                                                                                value_935 = local_t2p_l60_9f8a8b22eb_899.get()
                                                                                _stmt_stack[-1].append(value_935)
                                                                                value_936 = _Cell(value_935)
                                                                                _stmt_stack[-1].append(value_936)
                                                                                value_937 = local_t2p_l61_2f58a2b6a6_904
                                                                                value_938 = value_937 + 1.0
                                                                                value_939 = _Cell(value_938)
                                                                                _stmt_stack[-1].append(value_939)
                                                                                value_940 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_936, value_939)
                                                                                local_t2p_l61_2f58a2b6a6_904 = value_940
                                                                        except _Continue:
                                                                            continue
                                                                        except _Break:
                                                                            break
                                                            except _Thrown as value_907:
                                                                if value_907.type_key == "_exception_e18b50ad06c684":
                                                                    with _roots.heap.scope_context:
                                                                        local_t2p_l64_adcd6ff785_940 = _roots.bind(_Cell(value_907.value))
                                                                        with _roots.heap.statement_context:
                                                                            value_942 = None
                                                                            try:
                                                                                try:
                                                                                    def value_944():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l61_2f58a2b6a6_904
                                                                                        with _roots.heap.statement_context:
                                                                                            value_945 = local_t2p_l60_9f8a8b22eb_899.get()
                                                                                            _stmt_stack[-1].append(value_945)
                                                                                            value_946 = _Cell(value_945)
                                                                                            _stmt_stack[-1].append(value_946)
                                                                                            value_947 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_946)
                                                                                    value_944()
                                                                                except _Thrown as value_943:
                                                                                    if value_943.type_key == "_exception_e18b50ad06c684":
                                                                                        with _roots.heap.scope_context:
                                                                                            local_t2p_l65_f9c133897b_947 = _roots.bind(_Cell(value_943.value))
                                                                                    else:
                                                                                        raise
                                                                            except BaseException as value_943:
                                                                                value_942 = value_943
                                                                            if not isinstance(value_942, (_Exit, _Abort)):
                                                                                try:
                                                                                    with _Unwinding(state, value_942):
                                                                                        pass
                                                                                except BaseException as value_943:
                                                                                    value_942 = value_943
                                                                            if value_942 is not None:
                                                                                raise value_942
                                                                        with _roots.heap.statement_context:
                                                                            value_949 = local_t2p_l64_adcd6ff785_940.get()
                                                                            _stmt_stack[-1].append(value_949)
                                                                            raise _Thrown("_exception_e18b50ad06c684", value_949, True)
                                                                else:
                                                                    raise
                                                        except BaseException as value_907:
                                                            value_906 = value_907
                                                        if not isinstance(value_906, (_Exit, _Abort)):
                                                            try:
                                                                with _Unwinding(state, value_906):
                                                                    with _roots.heap.statement_context:
                                                                        value_950 = local_t2p_l60_9f8a8b22eb_899.get()
                                                                        _stmt_stack[-1].append(value_950)
                                                                        value_951 = _Cell(value_950)
                                                                        _stmt_stack[-1].append(value_951)
                                                                        value_952 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_951)
                                                            except BaseException as value_907:
                                                                value_906 = value_907
                                                        if value_906 is not None:
                                                            raise value_906
                                            _stmt_stack.append([])
                                            try:
                                                value_953 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_953)
                                                raise _Thrown("_exception_55d266cb52e392", value_953, True)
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
                                        value_891()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_954 = local_t2p_l40_8779ef86a9_265
                                    value_955 = value_954 <= 7
                                    if value_955:
                                        def value_956():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_957 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_957)
                                                value_958 = _Cell(value_957)
                                                _stmt_stack[-1].append(value_958)
                                                value_959 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_958)
                                                _stmt_stack[-1].append(value_959)
                                                value_960 = _Cell(value_959)
                                                _stmt_stack[-1].append(value_960)
                                                value_961 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_961)
                                                value_962 = _Cell(value_961)
                                                _stmt_stack[-1].append(value_962)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_963 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_963)
                                                        value_964 = _Cell(value_963)
                                                        _stmt_stack[-1].append(value_964)
                                                        value_965 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_964)
                                                        _stmt_stack[-1].append(value_965)
                                                        value_966 = _Cell(value_965)
                                                        _stmt_stack[-1].append(value_966)
                                                        value_967 = _Cell("left")
                                                        _stmt_stack[-1].append(value_967)
                                                        value_968 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_966, value_967)
                                                        _stmt_stack[-1].append(value_968)
                                                        value_969 = _Cell(value_968)
                                                        _stmt_stack[-1].append(value_969)
                                                        value_970 = _roots.keep(_Vector([value_969], 1))
                                                        local_t2p_l66_5e235f308e_970 = _roots.bind(_Cell(value_970))
                                                    value_972 = _roots.keep(local_t2p_l66_5e235f308e_970)
                                                    value_973 = value_972
                                                value_974 = _Cell(value_973)
                                                _stmt_stack[-1].append(value_974)
                                                value_975 = _Cell("check")
                                                _stmt_stack[-1].append(value_975)
                                                value_976 = _Cell(True)
                                                _stmt_stack[-1].append(value_976)
                                                value_977 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_960, value_962, value_974, value_975, value_976)
                                                _stmt_stack[-1].append(value_977)
                                            with _roots.heap.statement_context:
                                                value_978 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_978)
                                                value_979 = _Cell(value_978)
                                                _stmt_stack[-1].append(value_979)
                                                value_980 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_979)
                                                _stmt_stack[-1].append(value_980)
                                                value_981 = _Cell(value_980)
                                                _stmt_stack[-1].append(value_981)
                                                value_982 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_982)
                                                value_983 = _Cell(value_982)
                                                _stmt_stack[-1].append(value_983)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_984 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_984)
                                                        value_985 = _Cell(value_984)
                                                        _stmt_stack[-1].append(value_985)
                                                        value_986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_985)
                                                        _stmt_stack[-1].append(value_986)
                                                        value_987 = _Cell(value_986)
                                                        _stmt_stack[-1].append(value_987)
                                                        value_988 = _Cell("right")
                                                        _stmt_stack[-1].append(value_988)
                                                        value_989 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_987, value_988)
                                                        _stmt_stack[-1].append(value_989)
                                                        value_990 = _Cell(value_989)
                                                        _stmt_stack[-1].append(value_990)
                                                        value_991 = _roots.keep(_Vector([value_990], 1))
                                                        local_t2p_l67_c324e1f797_991 = _roots.bind(_Cell(value_991))
                                                    value_993 = _roots.keep(local_t2p_l67_c324e1f797_991)
                                                    value_994 = value_993
                                                value_995 = _Cell(value_994)
                                                _stmt_stack[-1].append(value_995)
                                                value_996 = _Cell("check")
                                                _stmt_stack[-1].append(value_996)
                                                value_997 = _Cell(True)
                                                _stmt_stack[-1].append(value_997)
                                                value_998 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_981, value_983, value_995, value_996, value_997)
                                                _stmt_stack[-1].append(value_998)
                                            _stmt_stack.append([])
                                            try:
                                                value_999 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_999)
                                                raise _Thrown("_exception_55d266cb52e392", value_999, True)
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
                                        value_956()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1000 = local_t2p_l40_8779ef86a9_265
                                    value_1001 = value_1000 <= 8
                                    if value_1001:
                                        pass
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
                                    value_1002 = local_t2p_l40_8779ef86a9_265
                                    value_1003 = value_1002 <= 9
                                    if value_1003:
                                        pass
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
                                    value_1004 = local_t2p_l40_8779ef86a9_265
                                    value_1005 = value_1004 <= 10
                                    if value_1005:
                                        pass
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
                                    value_1006 = local_t2p_l40_8779ef86a9_265
                                    value_1007 = value_1006 <= 11
                                    if value_1007:
                                        pass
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
                                    value_1008 = local_t2p_l40_8779ef86a9_265
                                    value_1009 = value_1008 <= 12
                                    if value_1009:
                                        pass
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
                                    value_1010 = local_t2p_l40_8779ef86a9_265
                                    value_1011 = value_1010 <= 13
                                    if value_1011:
                                        pass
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
                                    value_1012 = local_t2p_l40_8779ef86a9_265
                                    value_1013 = value_1012 <= 14
                                    if value_1013:
                                        pass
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
                                    value_1014 = local_t2p_l40_8779ef86a9_265
                                    value_1015 = value_1014 <= 15
                                    if value_1015:
                                        pass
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
                                    value_1016 = local_t2p_l40_8779ef86a9_265
                                    value_1017 = value_1016 <= 16
                                    if value_1017:
                                        def value_1018():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_1019 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_1019)
                                                value_1020 = _Cell(value_1019)
                                                _stmt_stack[-1].append(value_1020)
                                                value_1021 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1020)
                                                _stmt_stack[-1].append(value_1021)
                                                value_1022 = _Cell(value_1021)
                                                _stmt_stack[-1].append(value_1022)
                                                value_1023 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1023)
                                                value_1024 = _Cell(value_1023)
                                                _stmt_stack[-1].append(value_1024)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1025 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_1025)
                                                        value_1026 = _Cell(value_1025)
                                                        _stmt_stack[-1].append(value_1026)
                                                        value_1027 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1026)
                                                        _stmt_stack[-1].append(value_1027)
                                                        value_1028 = _Cell(value_1027)
                                                        _stmt_stack[-1].append(value_1028)
                                                        value_1029 = _Cell("innerType")
                                                        _stmt_stack[-1].append(value_1029)
                                                        value_1030 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1028, value_1029)
                                                        _stmt_stack[-1].append(value_1030)
                                                        value_1031 = _Cell(value_1030)
                                                        _stmt_stack[-1].append(value_1031)
                                                        value_1032 = _roots.keep(_Vector([value_1031], 1))
                                                        local_t2p_l68_7c1e8a52bd_1032 = _roots.bind(_Cell(value_1032))
                                                    value_1034 = _roots.keep(local_t2p_l68_7c1e8a52bd_1032)
                                                    value_1035 = value_1034
                                                value_1036 = _Cell(value_1035)
                                                _stmt_stack[-1].append(value_1036)
                                                value_1037 = _Cell("check")
                                                _stmt_stack[-1].append(value_1037)
                                                value_1038 = _Cell(True)
                                                _stmt_stack[-1].append(value_1038)
                                                value_1039 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1022, value_1024, value_1036, value_1037, value_1038)
                                                _stmt_stack[-1].append(value_1039)
                                            _stmt_stack.append([])
                                            try:
                                                value_1040 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_1040)
                                                raise _Thrown("_exception_55d266cb52e392", value_1040, True)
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
                                        value_1018()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1041 = local_t2p_l40_8779ef86a9_265
                                    value_1042 = value_1041 <= 17
                                    if value_1042:
                                        def value_1043():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_1044 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_1044)
                                                value_1045 = _Cell(value_1044)
                                                _stmt_stack[-1].append(value_1045)
                                                value_1046 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1045)
                                                _stmt_stack[-1].append(value_1046)
                                                value_1047 = _Cell(value_1046)
                                                _stmt_stack[-1].append(value_1047)
                                                value_1048 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1048)
                                                value_1049 = _Cell(value_1048)
                                                _stmt_stack[-1].append(value_1049)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1050 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_1050)
                                                        value_1051 = _Cell(value_1050)
                                                        _stmt_stack[-1].append(value_1051)
                                                        value_1052 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1051)
                                                        _stmt_stack[-1].append(value_1052)
                                                        value_1053 = _Cell(value_1052)
                                                        _stmt_stack[-1].append(value_1053)
                                                        value_1054 = _Cell("in")
                                                        _stmt_stack[-1].append(value_1054)
                                                        value_1055 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1053, value_1054)
                                                        _stmt_stack[-1].append(value_1055)
                                                        value_1056 = _Cell(value_1055)
                                                        _stmt_stack[-1].append(value_1056)
                                                        value_1057 = _roots.keep(_Vector([value_1056], 1))
                                                        local_t2p_l69_b7c6e616fa_1057 = _roots.bind(_Cell(value_1057))
                                                    value_1059 = _roots.keep(local_t2p_l69_b7c6e616fa_1057)
                                                    value_1060 = value_1059
                                                value_1061 = _Cell(value_1060)
                                                _stmt_stack[-1].append(value_1061)
                                                value_1062 = _Cell("check")
                                                _stmt_stack[-1].append(value_1062)
                                                value_1063 = _Cell(True)
                                                _stmt_stack[-1].append(value_1063)
                                                value_1064 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1047, value_1049, value_1061, value_1062, value_1063)
                                                _stmt_stack[-1].append(value_1064)
                                            with _roots.heap.statement_context:
                                                value_1065 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_1065)
                                                value_1066 = _Cell(value_1065)
                                                _stmt_stack[-1].append(value_1066)
                                                value_1067 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1066)
                                                _stmt_stack[-1].append(value_1067)
                                                value_1068 = _Cell(value_1067)
                                                _stmt_stack[-1].append(value_1068)
                                                value_1069 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1069)
                                                value_1070 = _Cell(value_1069)
                                                _stmt_stack[-1].append(value_1070)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1071 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_1071)
                                                        value_1072 = _Cell(value_1071)
                                                        _stmt_stack[-1].append(value_1072)
                                                        value_1073 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1072)
                                                        _stmt_stack[-1].append(value_1073)
                                                        value_1074 = _Cell(value_1073)
                                                        _stmt_stack[-1].append(value_1074)
                                                        value_1075 = _Cell("out")
                                                        _stmt_stack[-1].append(value_1075)
                                                        value_1076 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1074, value_1075)
                                                        _stmt_stack[-1].append(value_1076)
                                                        value_1077 = _Cell(value_1076)
                                                        _stmt_stack[-1].append(value_1077)
                                                        value_1078 = _roots.keep(_Vector([value_1077], 1))
                                                        local_t2p_l70_df915044d4_1078 = _roots.bind(_Cell(value_1078))
                                                    value_1080 = _roots.keep(local_t2p_l70_df915044d4_1078)
                                                    value_1081 = value_1080
                                                value_1082 = _Cell(value_1081)
                                                _stmt_stack[-1].append(value_1082)
                                                value_1083 = _Cell("check")
                                                _stmt_stack[-1].append(value_1083)
                                                value_1084 = _Cell(True)
                                                _stmt_stack[-1].append(value_1084)
                                                value_1085 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1068, value_1070, value_1082, value_1083, value_1084)
                                                _stmt_stack[-1].append(value_1085)
                                            _stmt_stack.append([])
                                            try:
                                                value_1086 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_1086)
                                                raise _Thrown("_exception_55d266cb52e392", value_1086, True)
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
                                        value_1043()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1087 = local_t2p_l40_8779ef86a9_265
                                    value_1088 = value_1087 <= 18
                                    if value_1088:
                                        def value_1089():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                value_1090 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_1090)
                                                value_1091 = _Cell(value_1090)
                                                _stmt_stack[-1].append(value_1091)
                                                value_1092 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1091)
                                                _stmt_stack[-1].append(value_1092)
                                                value_1093 = _Cell(value_1092)
                                                _stmt_stack[-1].append(value_1093)
                                                value_1094 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1094)
                                                value_1095 = _Cell(value_1094)
                                                _stmt_stack[-1].append(value_1095)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1096 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_1096)
                                                        value_1097 = _Cell(value_1096)
                                                        _stmt_stack[-1].append(value_1097)
                                                        value_1098 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1097)
                                                        _stmt_stack[-1].append(value_1098)
                                                        value_1099 = _Cell(value_1098)
                                                        _stmt_stack[-1].append(value_1099)
                                                        value_1100 = _Cell("input")
                                                        _stmt_stack[-1].append(value_1100)
                                                        value_1101 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1099, value_1100)
                                                        _stmt_stack[-1].append(value_1101)
                                                        value_1102 = _Cell(value_1101)
                                                        _stmt_stack[-1].append(value_1102)
                                                        value_1103 = _roots.keep(_Vector([value_1102], 1))
                                                        local_t2p_l71_410ee583b3_1103 = _roots.bind(_Cell(value_1103))
                                                    value_1105 = _roots.keep(local_t2p_l71_410ee583b3_1103)
                                                    value_1106 = value_1105
                                                value_1107 = _Cell(value_1106)
                                                _stmt_stack[-1].append(value_1107)
                                                value_1108 = _Cell("check")
                                                _stmt_stack[-1].append(value_1108)
                                                value_1109 = _Cell(True)
                                                _stmt_stack[-1].append(value_1109)
                                                value_1110 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1093, value_1095, value_1107, value_1108, value_1109)
                                                _stmt_stack[-1].append(value_1110)
                                            with _roots.heap.statement_context:
                                                value_1111 = local_t2p_l22_ac72df1520_17.get()
                                                _stmt_stack[-1].append(value_1111)
                                                value_1112 = _Cell(value_1111)
                                                _stmt_stack[-1].append(value_1112)
                                                value_1113 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1112)
                                                _stmt_stack[-1].append(value_1113)
                                                value_1114 = _Cell(value_1113)
                                                _stmt_stack[-1].append(value_1114)
                                                value_1115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1115)
                                                value_1116 = _Cell(value_1115)
                                                _stmt_stack[-1].append(value_1116)
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1117 = local_t2p_l25_e68f9c066f_29.get()
                                                        _stmt_stack[-1].append(value_1117)
                                                        value_1118 = _Cell(value_1117)
                                                        _stmt_stack[-1].append(value_1118)
                                                        value_1119 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1118)
                                                        _stmt_stack[-1].append(value_1119)
                                                        value_1120 = _Cell(value_1119)
                                                        _stmt_stack[-1].append(value_1120)
                                                        value_1121 = _Cell("output")
                                                        _stmt_stack[-1].append(value_1121)
                                                        value_1122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1120, value_1121)
                                                        _stmt_stack[-1].append(value_1122)
                                                        value_1123 = _Cell(value_1122)
                                                        _stmt_stack[-1].append(value_1123)
                                                        value_1124 = _roots.keep(_Vector([value_1123], 1))
                                                        local_t2p_l72_8a8b358134_1124 = _roots.bind(_Cell(value_1124))
                                                    value_1126 = _roots.keep(local_t2p_l72_8a8b358134_1124)
                                                    value_1127 = value_1126
                                                value_1128 = _Cell(value_1127)
                                                _stmt_stack[-1].append(value_1128)
                                                value_1129 = _Cell("check")
                                                _stmt_stack[-1].append(value_1129)
                                                value_1130 = _Cell(True)
                                                _stmt_stack[-1].append(value_1130)
                                                value_1131 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1114, value_1116, value_1128, value_1129, value_1130)
                                                _stmt_stack[-1].append(value_1131)
                                            _stmt_stack.append([])
                                            try:
                                                value_1132 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_1132)
                                                raise _Thrown("_exception_55d266cb52e392", value_1132, True)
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
                                        value_1089()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1133 = local_t2p_l40_8779ef86a9_265
                                    value_1134 = value_1133 <= 19
                                    if value_1134:
                                        def value_1135():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1136 = _Cell("inner")
                                                        _stmt_stack[-1].append(value_1136)
                                                        value_1137 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1137)
                                                        value_1138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1136, value_1137)
                                                        _stmt_stack[-1].append(value_1138)
                                                        local_t2p_l73_0c46b7f83c_1138 = value_1138
                                                        _roots.scopes[-1].append(local_t2p_l73_0c46b7f83c_1138)
                                                    with _roots.heap.statement_context:
                                                        value_1140 = local_t2p_l73_0c46b7f83c_1138
                                                        value_1141 = _Cell(value_1140)
                                                        _stmt_stack[-1].append(value_1141)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1142 = local_t2p_l25_e68f9c066f_29.get()
                                                                _stmt_stack[-1].append(value_1142)
                                                                value_1143 = _Cell(value_1142)
                                                                _stmt_stack[-1].append(value_1143)
                                                                value_1144 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1143)
                                                                _stmt_stack[-1].append(value_1144)
                                                                value_1145 = _Cell(value_1144)
                                                                _stmt_stack[-1].append(value_1145)
                                                                value_1146 = _Cell("_cachedInner")
                                                                _stmt_stack[-1].append(value_1146)
                                                                value_1147 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1145, value_1146)
                                                                _stmt_stack[-1].append(value_1147)
                                                                local_t2p_l74_dfd2936577_1147 = value_1147
                                                                _roots.scopes[-1].append(local_t2p_l74_dfd2936577_1147)
                                                            value_1149 = local_t2p_l74_dfd2936577_1147
                                                            value_1150 = value_1149.tag
                                                            value_1151 = value_1150 == 0
                                                            value_1152 = value_1151
                                                            if not value_1151:
                                                                value_1153 = local_t2p_l74_dfd2936577_1147
                                                                value_1154 = value_1153.tag
                                                                value_1155 = value_1154 == 1
                                                                value_1152 = value_1155
                                                            if value_1152:
                                                                value_1157 = local_t2p_l19_4c1a73dcb3_5.get()
                                                                _stmt_stack[-1].append(value_1157)
                                                                value_1158 = _Cell(value_1157)
                                                                _stmt_stack[-1].append(value_1158)
                                                                value_1159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1158)
                                                                if value_1159:
                                                                    value_1161 = local_t2p_l17_abcbcd630c_3.get()
                                                                    _stmt_stack[-1].append(value_1161)
                                                                    value_1162 = _Cell(value_1161)
                                                                    _stmt_stack[-1].append(value_1162)
                                                                    value_1163 = _Cell("_zod")
                                                                    _stmt_stack[-1].append(value_1163)
                                                                    value_1164 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1162, value_1163)
                                                                    _stmt_stack[-1].append(value_1164)
                                                                    value_1165 = _Cell(value_1164)
                                                                    _stmt_stack[-1].append(value_1165)
                                                                    value_1166 = _Cell("innerType")
                                                                    _stmt_stack[-1].append(value_1166)
                                                                    value_1167 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1165, value_1166)
                                                                    _stmt_stack[-1].append(value_1167)
                                                                    value_1160 = value_1167
                                                                else:
                                                                    value_1168 = _Cell("undefined")
                                                                    _stmt_stack[-1].append(value_1168)
                                                                    value_1169 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1169)
                                                                    value_1170 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1168, value_1169)
                                                                    _stmt_stack[-1].append(value_1170)
                                                                    value_1160 = value_1170
                                                                value_1156 = value_1160
                                                            else:
                                                                value_1171 = local_t2p_l74_dfd2936577_1147
                                                                value_1156 = value_1171
                                                            value_1172 = _roots.keep(value_1156)
                                                        value_1173 = _Cell(value_1172)
                                                        _stmt_stack[-1].append(value_1173)
                                                        value_1174 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1141, value_1173)
                                                    with _roots.heap.statement_context:
                                                        value_1175 = local_t2p_l24_80c640f929_25.get()
                                                        _stmt_stack[-1].append(value_1175)
                                                        value_1176 = _Cell(value_1175)
                                                        _stmt_stack[-1].append(value_1176)
                                                        value_1177 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1176)
                                                        _stmt_stack[-1].append(value_1177)
                                                        value_1178 = _Cell(value_1177)
                                                        _stmt_stack[-1].append(value_1178)
                                                        value_1179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1179)
                                                        value_1180 = _Cell(value_1179)
                                                        _stmt_stack[-1].append(value_1180)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_1181 = local_t2p_l73_0c46b7f83c_1138
                                                                value_1182 = _Cell(value_1181)
                                                                _stmt_stack[-1].append(value_1182)
                                                                value_1183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1182)
                                                                _stmt_stack[-1].append(value_1183)
                                                                value_1184 = _Cell(value_1183)
                                                                _stmt_stack[-1].append(value_1184)
                                                                value_1185 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1184)
                                                                if value_1185:
                                                                    value_1187 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996")
                                                                    _stmt_stack[-1].append(value_1187)
                                                                    value_1188 = _Cell("isRecursive")
                                                                    _stmt_stack[-1].append(value_1188)
                                                                    value_1189 = _Cell(3.0)
                                                                    _stmt_stack[-1].append(value_1189)
                                                                    value_1190 = _Cell("function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}")
                                                                    _stmt_stack[-1].append(value_1190)
                                                                    value_1191 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1191)
                                                                    value_1192 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1192)
                                                                    def value_1193():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_1193()
                                                                        return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
                                                                    value_1194 = _roots.keep(value_1193())
                                                                    value_1195 = _Cell(value_1194)
                                                                    _stmt_stack[-1].append(value_1195)
                                                                    value_1196 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1187, value_1188, value_1189, value_1190, value_1191, value_1192, value_1195)
                                                                    _stmt_stack[-1].append(value_1196)
                                                                    value_1197 = _Cell(value_1196)
                                                                    _stmt_stack[-1].append(value_1197)
                                                                    value_1198 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_1198)
                                                                    value_1199 = _Cell(value_1198)
                                                                    _stmt_stack[-1].append(value_1199)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1200 = local_t2p_l73_0c46b7f83c_1138
                                                                            value_1201 = _Cell(value_1200)
                                                                            _stmt_stack[-1].append(value_1201)
                                                                            value_1202 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1201)
                                                                            _stmt_stack[-1].append(value_1202)
                                                                            value_1203 = _Cell(value_1202)
                                                                            _stmt_stack[-1].append(value_1203)
                                                                            value_1204 = local_t2p_l18_8601e4b9fd_4.get()
                                                                            _stmt_stack[-1].append(value_1204)
                                                                            value_1205 = _Cell(value_1204)
                                                                            _stmt_stack[-1].append(value_1205)
                                                                            value_1206 = False
                                                                            value_1207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1206,))
                                                                            _stmt_stack[-1].append(value_1207)
                                                                            value_1208 = _Cell(value_1207)
                                                                            _stmt_stack[-1].append(value_1208)
                                                                            value_1209 = _roots.keep(_Vector([value_1203, value_1205, value_1208], 3))
                                                                            local_t2p_l75_8904cfc5f1_1209 = _roots.bind(_Cell(value_1209))
                                                                        value_1211 = _roots.keep(local_t2p_l75_8904cfc5f1_1209)
                                                                        value_1212 = value_1211
                                                                    value_1213 = _Cell(value_1212)
                                                                    _stmt_stack[-1].append(value_1213)
                                                                    value_1214 = _Cell("isRecursive")
                                                                    _stmt_stack[-1].append(value_1214)
                                                                    value_1215 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_1215)
                                                                    value_1216 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1197, value_1199, value_1213, value_1214, value_1215)
                                                                    _stmt_stack[-1].append(value_1216)
                                                                    value_1186 = value_1216
                                                                else:
                                                                    value_1217 = state.global____npm_cache_packages_e149b34141797f1bdf_c90c5a8e6d.get()
                                                                    _stmt_stack[-1].append(value_1217)
                                                                    value_1218 = _Cell(value_1217)
                                                                    _stmt_stack[-1].append(value_1218)
                                                                    value_1219 = _Cell("ASSUMED")
                                                                    _stmt_stack[-1].append(value_1219)
                                                                    value_1220 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1218, value_1219)
                                                                    _stmt_stack[-1].append(value_1220)
                                                                    value_1186 = value_1220
                                                                value_1221 = _Cell(value_1186)
                                                                _stmt_stack[-1].append(value_1221)
                                                                value_1222 = _roots.keep(_Vector([value_1221], 1))
                                                                local_t2p_l76_7abea40ec6_1222 = _roots.bind(_Cell(value_1222))
                                                            value_1224 = _roots.keep(local_t2p_l76_7abea40ec6_1222)
                                                            value_1225 = value_1224
                                                        value_1226 = _Cell(value_1225)
                                                        _stmt_stack[-1].append(value_1226)
                                                        value_1227 = _Cell("merge")
                                                        _stmt_stack[-1].append(value_1227)
                                                        value_1228 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1228)
                                                        value_1229 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1178, value_1180, value_1226, value_1227, value_1228)
                                                        _stmt_stack[-1].append(value_1229)
                                                    with _roots.heap.statement_context:
                                                        value_1230 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                        _stmt_stack[-1].append(value_1230)
                                                        raise _Thrown("_exception_55d266cb52e392", value_1230, True)
                                        value_1135()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1231 = local_t2p_l40_8779ef86a9_265
                                    value_1232 = value_1231 <= 20
                                    if value_1232:
                                        pass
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
                                    value_1233 = local_t2p_l40_8779ef86a9_265
                                    value_1234 = value_1233 <= 21
                                    if value_1234:
                                        pass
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
                                    value_1235 = local_t2p_l40_8779ef86a9_265
                                    value_1236 = value_1235 <= 22
                                    if value_1236:
                                        pass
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
                                    value_1237 = local_t2p_l40_8779ef86a9_265
                                    value_1238 = value_1237 <= 23
                                    if value_1238:
                                        pass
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
                                    value_1239 = local_t2p_l40_8779ef86a9_265
                                    value_1240 = value_1239 <= 24
                                    if value_1240:
                                        pass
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
                                    value_1241 = local_t2p_l40_8779ef86a9_265
                                    value_1242 = value_1241 <= 25
                                    if value_1242:
                                        pass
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
                                    value_1243 = local_t2p_l40_8779ef86a9_265
                                    value_1244 = value_1243 <= 26
                                    if value_1244:
                                        pass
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
                                    value_1245 = local_t2p_l40_8779ef86a9_265
                                    value_1246 = value_1245 <= 27
                                    if value_1246:
                                        pass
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
                                    value_1247 = local_t2p_l40_8779ef86a9_265
                                    value_1248 = value_1247 <= 28
                                    if value_1248:
                                        pass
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
                                    value_1249 = local_t2p_l40_8779ef86a9_265
                                    value_1250 = value_1249 <= 29
                                    if value_1250:
                                        pass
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
                                    value_1251 = local_t2p_l40_8779ef86a9_265
                                    value_1252 = value_1251 <= 30
                                    if value_1252:
                                        pass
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
                                    value_1253 = local_t2p_l40_8779ef86a9_265
                                    value_1254 = value_1253 <= 31
                                    if value_1254:
                                        pass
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
                                    value_1255 = local_t2p_l40_8779ef86a9_265
                                    value_1256 = value_1255 <= 32
                                    if value_1256:
                                        pass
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
                                    value_1257 = local_t2p_l40_8779ef86a9_265
                                    value_1258 = value_1257 <= 33
                                    if value_1258:
                                        pass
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
                                    value_1259 = local_t2p_l40_8779ef86a9_265
                                    value_1260 = value_1259 <= 34
                                    if value_1260:
                                        pass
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
                                    value_1261 = local_t2p_l40_8779ef86a9_265
                                    value_1262 = value_1261 <= 35
                                    if value_1262:
                                        pass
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
                                    value_1263 = local_t2p_l40_8779ef86a9_265
                                    value_1264 = value_1263 <= 36
                                    if value_1264:
                                        pass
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
                                    value_1265 = local_t2p_l40_8779ef86a9_265
                                    value_1266 = value_1265 <= 37
                                    if value_1266:
                                        pass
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
                                    value_1267 = local_t2p_l40_8779ef86a9_265
                                    value_1268 = value_1267 <= 38
                                    if value_1268:
                                        pass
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
                                    value_1269 = local_t2p_l40_8779ef86a9_265
                                    value_1270 = value_1269 <= 39
                                    if value_1270:
                                        def value_1271():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            _stmt_stack.append([])
                                            try:
                                                value_1272 = unit_c5fb72d46400.Type____npm_cache_packages_e149b34141797f1bdf_5445fccfe9._empty_0
                                                _stmt_stack[-1].append(value_1272)
                                                raise _Thrown("_exception_55d266cb52e392", value_1272, True)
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
                                        value_1271()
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
                                    value_1273 = local_t2p_l40_8779ef86a9_265
                                    value_1274 = value_1273 <= 40
                                    if value_1274:
                                        def value_1275():
                                            nonlocal local_t2p_l40_8779ef86a9_265
                                            with _roots.heap.statement_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_1276 = local_t2p_l26_3953cfda15_33.get()
                                                    _stmt_stack[-1].append(value_1276)
                                                    value_1277 = _Cell(value_1276)
                                                    _stmt_stack[-1].append(value_1277)
                                                    value_1278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1277)
                                                    _stmt_stack[-1].append(value_1278)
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
                                                            value_1279 = _Cell("key")
                                                            _stmt_stack[-1].append(value_1279)
                                                            value_1280 = _Cell(False)
                                                            _stmt_stack[-1].append(value_1280)
                                                            value_1281 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1279, value_1280)
                                                            _stmt_stack[-1].append(value_1281)
                                                            local_t2p_l77_93acd82ba8_1281 = value_1281
                                                            _roots.scopes[-1].append(local_t2p_l77_93acd82ba8_1281)
                                                        with _roots.heap.statement_context:
                                                            value_1283 = local_t2p_l25_e68f9c066f_29.get()
                                                            _stmt_stack[-1].append(value_1283)
                                                            value_1284 = _Cell(value_1283)
                                                            _stmt_stack[-1].append(value_1284)
                                                            value_1285 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1284)
                                                            _stmt_stack[-1].append(value_1285)
                                                            value_1286 = _Cell(value_1285)
                                                            _stmt_stack[-1].append(value_1286)
                                                            value_1287 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForInStart_311950____7261e1a6dc(state, value_1286)
                                                            _stmt_stack[-1].append(value_1287)
                                                            local_t2p_l78_74f2c69a00_1287 = value_1287
                                                            _roots.scopes[-1].append(local_t2p_l78_74f2c69a00_1287)
                                                        with _roots.heap.statement_context:
                                                            while True:
                                                                with _roots.heap.statement_context:
                                                                    value_1289 = local_t2p_l78_74f2c69a00_1287
                                                                    value_1290 = _Cell(value_1289)
                                                                    _stmt_stack[-1].append(value_1290)
                                                                    value_1291 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsForInNext_315752____1ec244e5d4(state, value_1290)
                                                                    value_1292 = value_1291
                                                                if not value_1292:
                                                                    break
                                                                try:
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_1293 = _Cell("key")
                                                                            _stmt_stack[-1].append(value_1293)
                                                                            value_1294 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_1294)
                                                                            value_1295 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1293, value_1294)
                                                                            _stmt_stack[-1].append(value_1295)
                                                                            local_t2p_l79_e582939d8a_1295 = value_1295
                                                                            _roots.scopes[-1].append(local_t2p_l79_e582939d8a_1295)
                                                                        with _roots.heap.statement_context:
                                                                            value_1297 = local_t2p_l79_e582939d8a_1295
                                                                            value_1298 = _Cell(value_1297)
                                                                            _stmt_stack[-1].append(value_1298)
                                                                            value_1299 = local_t2p_l78_74f2c69a00_1287
                                                                            value_1300 = _Cell(value_1299)
                                                                            _stmt_stack[-1].append(value_1300)
                                                                            value_1301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForInValue_316328____8e4a295f0b(state, value_1300)
                                                                            _stmt_stack[-1].append(value_1301)
                                                                            value_1302 = _Cell(value_1301)
                                                                            _stmt_stack[-1].append(value_1302)
                                                                            value_1303 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1298, value_1302)
                                                                        with _roots.heap.statement_context:
                                                                            value_1304 = _Cell("desc")
                                                                            _stmt_stack[-1].append(value_1304)
                                                                            value_1305 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_1305)
                                                                            value_1306 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1304, value_1305)
                                                                            _stmt_stack[-1].append(value_1306)
                                                                            local_t2p_l80_57d75c6e32_1306 = value_1306
                                                                            _roots.scopes[-1].append(local_t2p_l80_57d75c6e32_1306)
                                                                        with _roots.heap.statement_context:
                                                                            value_1308 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_1308)
                                                                            value_1309 = _Cell(False)
                                                                            _stmt_stack[-1].append(value_1309)
                                                                            value_1310 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1308, value_1309)
                                                                            _stmt_stack[-1].append(value_1310)
                                                                            local_t2p_l81_ac80d6242e_1310 = _roots.bind(_Cell(value_1310))
                                                                        with _roots.heap.statement_context:
                                                                            value_1312 = local_t2p_l80_57d75c6e32_1306
                                                                            value_1313 = _Cell(value_1312)
                                                                            _stmt_stack[-1].append(value_1313)
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1314 = _Cell("Object")
                                                                                    _stmt_stack[-1].append(value_1314)
                                                                                    value_1315 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_1315)
                                                                                    value_1316 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1314, value_1315)
                                                                                    _stmt_stack[-1].append(value_1316)
                                                                                    local_t2p_l82_620cd159b2_1316 = value_1316
                                                                                    _roots.scopes[-1].append(local_t2p_l82_620cd159b2_1316)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1318 = local_t2p_l82_620cd159b2_1316
                                                                                    value_1319 = _Cell(value_1318)
                                                                                    _stmt_stack[-1].append(value_1319)
                                                                                    value_1320 = "getOwnPropertyDescriptor"
                                                                                    value_1321 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1320,))
                                                                                    _stmt_stack[-1].append(value_1321)
                                                                                    value_1322 = _Cell(value_1321)
                                                                                    _stmt_stack[-1].append(value_1322)
                                                                                    value_1323 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1319, value_1322)
                                                                                    _stmt_stack[-1].append(value_1323)
                                                                                    local_t2p_l83_8862fa430a_1323 = value_1323
                                                                                    _roots.scopes[-1].append(local_t2p_l83_8862fa430a_1323)
                                                                                with _roots.heap.statement_context:
                                                                                    value_1325 = local_t2p_l82_620cd159b2_1316
                                                                                    value_1326 = _Cell(value_1325)
                                                                                    _stmt_stack[-1].append(value_1326)
                                                                                    value_1327 = local_t2p_l83_8862fa430a_1323
                                                                                    value_1328 = _Cell(value_1327)
                                                                                    _stmt_stack[-1].append(value_1328)
                                                                                    value_1329 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1326, value_1328)
                                                                                    _stmt_stack[-1].append(value_1329)
                                                                                    local_t2p_l84_b80febd6a6_1329 = value_1329
                                                                                    _roots.scopes[-1].append(local_t2p_l84_b80febd6a6_1329)
                                                                                value_1331 = local_t2p_l84_b80febd6a6_1329
                                                                                value_1332 = _Cell(value_1331)
                                                                                _stmt_stack[-1].append(value_1332)
                                                                                value_1333 = local_t2p_l82_620cd159b2_1316
                                                                                value_1334 = _Cell(value_1333)
                                                                                _stmt_stack[-1].append(value_1334)
                                                                                value_1335 = local_t2p_l83_8862fa430a_1323
                                                                                value_1336 = _Cell(value_1335)
                                                                                _stmt_stack[-1].append(value_1336)
                                                                                with _roots.heap.scope_context:
                                                                                    with _roots.heap.statement_context:
                                                                                        value_1337 = local_t2p_l25_e68f9c066f_29.get()
                                                                                        _stmt_stack[-1].append(value_1337)
                                                                                        value_1338 = _Cell(value_1337)
                                                                                        _stmt_stack[-1].append(value_1338)
                                                                                        value_1339 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1338)
                                                                                        _stmt_stack[-1].append(value_1339)
                                                                                        value_1340 = _Cell(value_1339)
                                                                                        _stmt_stack[-1].append(value_1340)
                                                                                        value_1341 = local_t2p_l79_e582939d8a_1295
                                                                                        value_1342 = _Cell(value_1341)
                                                                                        _stmt_stack[-1].append(value_1342)
                                                                                        value_1343 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1342)
                                                                                        _stmt_stack[-1].append(value_1343)
                                                                                        value_1344 = _Cell(value_1343)
                                                                                        _stmt_stack[-1].append(value_1344)
                                                                                        value_1345 = _roots.keep(_Vector([value_1340, value_1344], 2))
                                                                                        local_t2p_l85_d19e62c43f_1345 = _roots.bind(_Cell(value_1345))
                                                                                    value_1347 = _roots.keep(local_t2p_l85_d19e62c43f_1345)
                                                                                    value_1348 = value_1347
                                                                                value_1349 = _Cell(value_1348)
                                                                                _stmt_stack[-1].append(value_1349)
                                                                                value_1350 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1332, value_1334, value_1336, value_1349)
                                                                                _stmt_stack[-1].append(value_1350)
                                                                                value_1351 = value_1350
                                                                            value_1352 = _Cell(value_1351)
                                                                            _stmt_stack[-1].append(value_1352)
                                                                            value_1353 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1313, value_1352)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1354 = local_t2p_l80_57d75c6e32_1306
                                                                                    value_1355 = _Cell(value_1354)
                                                                                    _stmt_stack[-1].append(value_1355)
                                                                                    value_1356 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1355)
                                                                                    _stmt_stack[-1].append(value_1356)
                                                                                    value_1357 = _Cell(value_1356)
                                                                                    _stmt_stack[-1].append(value_1357)
                                                                                    value_1358 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1357)
                                                                                    value_1359 = not (value_1358)
                                                                                    value_1360 = value_1359
                                                                                    value_1361 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1360,))
                                                                                    _stmt_stack[-1].append(value_1361)
                                                                                    local_t2p_l86_e42fdd540d_1361 = value_1361
                                                                                    _roots.scopes[-1].append(local_t2p_l86_e42fdd540d_1361)
                                                                                value_1363 = local_t2p_l86_e42fdd540d_1361
                                                                                value_1364 = _Cell(value_1363)
                                                                                _stmt_stack[-1].append(value_1364)
                                                                                value_1365 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1364)
                                                                                if value_1365:
                                                                                    value_1367 = local_t2p_l86_e42fdd540d_1361
                                                                                    value_1366 = value_1367
                                                                                else:
                                                                                    value_1368 = local_t2p_l80_57d75c6e32_1306
                                                                                    value_1369 = _Cell(value_1368)
                                                                                    _stmt_stack[-1].append(value_1369)
                                                                                    value_1370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1369)
                                                                                    _stmt_stack[-1].append(value_1370)
                                                                                    value_1371 = _Cell(value_1370)
                                                                                    _stmt_stack[-1].append(value_1371)
                                                                                    value_1372 = _Cell("get")
                                                                                    _stmt_stack[-1].append(value_1372)
                                                                                    value_1373 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1371, value_1372)
                                                                                    _stmt_stack[-1].append(value_1373)
                                                                                    value_1366 = value_1373
                                                                                value_1374 = _roots.keep(value_1366)
                                                                            value_1375 = _Cell(value_1374)
                                                                            _stmt_stack[-1].append(value_1375)
                                                                            value_1376 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1375)
                                                                            if value_1376:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_1377 = local_t2p_l81_ac80d6242e_1310.get()
                                                                            _stmt_stack[-1].append(value_1377)
                                                                            value_1378 = _Cell(value_1377)
                                                                            _stmt_stack[-1].append(value_1378)
                                                                            value_1379 = local_t2p_l80_57d75c6e32_1306
                                                                            value_1380 = _Cell(value_1379)
                                                                            _stmt_stack[-1].append(value_1380)
                                                                            value_1381 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1380)
                                                                            _stmt_stack[-1].append(value_1381)
                                                                            value_1382 = _Cell(value_1381)
                                                                            _stmt_stack[-1].append(value_1382)
                                                                            value_1383 = _Cell("value")
                                                                            _stmt_stack[-1].append(value_1383)
                                                                            value_1384 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1382, value_1383)
                                                                            _stmt_stack[-1].append(value_1384)
                                                                            value_1385 = _Cell(value_1384)
                                                                            _stmt_stack[-1].append(value_1385)
                                                                            value_1386 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1378, value_1385)
                                                                        with _roots.heap.statement_context:
                                                                            with _roots.heap.scope_context:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1387 = local_t2p_l81_ac80d6242e_1310.get()
                                                                                    _stmt_stack[-1].append(value_1387)
                                                                                    value_1388 = _Cell(value_1387)
                                                                                    _stmt_stack[-1].append(value_1388)
                                                                                    value_1389 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1388)
                                                                                    _stmt_stack[-1].append(value_1389)
                                                                                    value_1390 = _Cell(value_1389)
                                                                                    _stmt_stack[-1].append(value_1390)
                                                                                    value_1391 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1390)
                                                                                    value_1392 = not (value_1391)
                                                                                    value_1393 = value_1392
                                                                                    value_1394 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1393,))
                                                                                    _stmt_stack[-1].append(value_1394)
                                                                                    local_t2p_l87_b8501ed3b0_1394 = value_1394
                                                                                    _roots.scopes[-1].append(local_t2p_l87_b8501ed3b0_1394)
                                                                                value_1396 = local_t2p_l87_b8501ed3b0_1394
                                                                                value_1397 = _Cell(value_1396)
                                                                                _stmt_stack[-1].append(value_1397)
                                                                                value_1398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1397)
                                                                                if value_1398:
                                                                                    value_1400 = local_t2p_l87_b8501ed3b0_1394
                                                                                    value_1399 = value_1400
                                                                                else:
                                                                                    value_1401 = local_t2p_l81_ac80d6242e_1310.get()
                                                                                    _stmt_stack[-1].append(value_1401)
                                                                                    value_1402 = _Cell(value_1401)
                                                                                    _stmt_stack[-1].append(value_1402)
                                                                                    value_1403 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1402)
                                                                                    _stmt_stack[-1].append(value_1403)
                                                                                    value_1404 = _Cell(value_1403)
                                                                                    _stmt_stack[-1].append(value_1404)
                                                                                    value_1405 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_1404)
                                                                                    value_1406 = value_1405
                                                                                    value_1407 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1406,))
                                                                                    _stmt_stack[-1].append(value_1407)
                                                                                    value_1408 = _Cell(value_1407)
                                                                                    _stmt_stack[-1].append(value_1408)
                                                                                    value_1409 = "object"
                                                                                    value_1410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1409,))
                                                                                    _stmt_stack[-1].append(value_1410)
                                                                                    value_1411 = _Cell(value_1410)
                                                                                    _stmt_stack[-1].append(value_1411)
                                                                                    value_1412 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_1408, value_1411)
                                                                                    value_1413 = not (value_1412)
                                                                                    value_1414 = value_1413
                                                                                    value_1415 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_1414,))
                                                                                    _stmt_stack[-1].append(value_1415)
                                                                                    value_1399 = value_1415
                                                                                value_1416 = _roots.keep(value_1399)
                                                                            value_1417 = _Cell(value_1416)
                                                                            _stmt_stack[-1].append(value_1417)
                                                                            value_1418 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1417)
                                                                            if value_1418:
                                                                                with _roots.heap.statement_context:
                                                                                    raise _Continue()
                                                                            else:
                                                                                pass
                                                                        with _roots.heap.statement_context:
                                                                            value_1419 = local_t2p_l81_ac80d6242e_1310.get()
                                                                            _stmt_stack[-1].append(value_1419)
                                                                            value_1420 = _Cell(value_1419)
                                                                            _stmt_stack[-1].append(value_1420)
                                                                            value_1421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1420)
                                                                            _stmt_stack[-1].append(value_1421)
                                                                            value_1422 = _Cell(value_1421)
                                                                            _stmt_stack[-1].append(value_1422)
                                                                            value_1423 = _Cell("_zod")
                                                                            _stmt_stack[-1].append(value_1423)
                                                                            value_1424 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_1422, value_1423)
                                                                            _stmt_stack[-1].append(value_1424)
                                                                            value_1425 = _Cell(value_1424)
                                                                            _stmt_stack[-1].append(value_1425)
                                                                            value_1426 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1425)
                                                                            if value_1426:
                                                                                with _roots.heap.statement_context:
                                                                                    value_1427 = local_t2p_l22_ac72df1520_17.get()
                                                                                    _stmt_stack[-1].append(value_1427)
                                                                                    value_1428 = _Cell(value_1427)
                                                                                    _stmt_stack[-1].append(value_1428)
                                                                                    value_1429 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1428)
                                                                                    _stmt_stack[-1].append(value_1429)
                                                                                    value_1430 = _Cell(value_1429)
                                                                                    _stmt_stack[-1].append(value_1430)
                                                                                    value_1431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                    _stmt_stack[-1].append(value_1431)
                                                                                    value_1432 = _Cell(value_1431)
                                                                                    _stmt_stack[-1].append(value_1432)
                                                                                    def value_1433():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1434 = local_t2p_l81_ac80d6242e_1310.get()
                                                                                                _stmt_stack[-1].append(value_1434)
                                                                                                value_1435 = _Cell(value_1434)
                                                                                                _stmt_stack[-1].append(value_1435)
                                                                                                value_1436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1435)
                                                                                                _stmt_stack[-1].append(value_1436)
                                                                                                value_1437 = _Cell(value_1436)
                                                                                                _stmt_stack[-1].append(value_1437)
                                                                                                value_1438 = _roots.keep(_Vector([value_1437], 1))
                                                                                                local_t2p_l88_53a4f681e3_1438 = _roots.bind(_Cell(value_1438))
                                                                                            value_1440 = _roots.keep(local_t2p_l88_53a4f681e3_1438)
                                                                                            value_1441 = value_1440
                                                                                        return value_1441
                                                                                    value_1442 = _roots.keep(value_1433())
                                                                                    value_1443 = _Cell(value_1442)
                                                                                    _stmt_stack[-1].append(value_1443)
                                                                                    value_1444 = _Cell("check")
                                                                                    _stmt_stack[-1].append(value_1444)
                                                                                    value_1445 = _Cell(True)
                                                                                    _stmt_stack[-1].append(value_1445)
                                                                                    value_1446 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1430, value_1432, value_1443, value_1444, value_1445)
                                                                                    _stmt_stack[-1].append(value_1446)
                                                                            else:
                                                                                with _roots.heap.statement_context:
                                                                                    def value_1447():
                                                                                        nonlocal local_t2p_l40_8779ef86a9_265
                                                                                        with _roots.heap.scope_context:
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1448 = _Cell("Array")
                                                                                                _stmt_stack[-1].append(value_1448)
                                                                                                value_1449 = _Cell(True)
                                                                                                _stmt_stack[-1].append(value_1449)
                                                                                                value_1450 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_1448, value_1449)
                                                                                                _stmt_stack[-1].append(value_1450)
                                                                                                local_t2p_l89_8ab40717a2_1450 = value_1450
                                                                                                _roots.scopes[-1].append(local_t2p_l89_8ab40717a2_1450)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1452 = local_t2p_l89_8ab40717a2_1450
                                                                                                value_1453 = _Cell(value_1452)
                                                                                                _stmt_stack[-1].append(value_1453)
                                                                                                value_1454 = "isArray"
                                                                                                value_1455 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1454,))
                                                                                                _stmt_stack[-1].append(value_1455)
                                                                                                value_1456 = _Cell(value_1455)
                                                                                                _stmt_stack[-1].append(value_1456)
                                                                                                value_1457 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1453, value_1456)
                                                                                                _stmt_stack[-1].append(value_1457)
                                                                                                local_t2p_l90_7eadb0def4_1457 = value_1457
                                                                                                _roots.scopes[-1].append(local_t2p_l90_7eadb0def4_1457)
                                                                                            with _roots.heap.statement_context:
                                                                                                value_1459 = local_t2p_l89_8ab40717a2_1450
                                                                                                value_1460 = _Cell(value_1459)
                                                                                                _stmt_stack[-1].append(value_1460)
                                                                                                value_1461 = local_t2p_l90_7eadb0def4_1457
                                                                                                value_1462 = _Cell(value_1461)
                                                                                                _stmt_stack[-1].append(value_1462)
                                                                                                value_1463 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1460, value_1462)
                                                                                                _stmt_stack[-1].append(value_1463)
                                                                                                local_t2p_l91_73f9084c56_1463 = value_1463
                                                                                                _roots.scopes[-1].append(local_t2p_l91_73f9084c56_1463)
                                                                                            value_1465 = local_t2p_l91_73f9084c56_1463
                                                                                            value_1466 = _Cell(value_1465)
                                                                                            _stmt_stack[-1].append(value_1466)
                                                                                            value_1467 = local_t2p_l89_8ab40717a2_1450
                                                                                            value_1468 = _Cell(value_1467)
                                                                                            _stmt_stack[-1].append(value_1468)
                                                                                            value_1469 = local_t2p_l90_7eadb0def4_1457
                                                                                            value_1470 = _Cell(value_1469)
                                                                                            _stmt_stack[-1].append(value_1470)
                                                                                            with _roots.heap.scope_context:
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_1471 = local_t2p_l81_ac80d6242e_1310.get()
                                                                                                    _stmt_stack[-1].append(value_1471)
                                                                                                    value_1472 = _Cell(value_1471)
                                                                                                    _stmt_stack[-1].append(value_1472)
                                                                                                    value_1473 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1472)
                                                                                                    _stmt_stack[-1].append(value_1473)
                                                                                                    value_1474 = _Cell(value_1473)
                                                                                                    _stmt_stack[-1].append(value_1474)
                                                                                                    value_1475 = _roots.keep(_Vector([value_1474], 1))
                                                                                                    local_t2p_l92_887e886a3b_1475 = _roots.bind(_Cell(value_1475))
                                                                                                value_1477 = _roots.keep(local_t2p_l92_887e886a3b_1475)
                                                                                                value_1478 = value_1477
                                                                                            value_1479 = _Cell(value_1478)
                                                                                            _stmt_stack[-1].append(value_1479)
                                                                                            value_1480 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1466, value_1468, value_1470, value_1479)
                                                                                            _stmt_stack[-1].append(value_1480)
                                                                                            value_1481 = value_1480
                                                                                        return value_1481
                                                                                    value_1482 = _roots.keep(value_1447())
                                                                                    value_1483 = _Cell(value_1482)
                                                                                    _stmt_stack[-1].append(value_1483)
                                                                                    value_1484 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_1483)
                                                                                    if value_1484:
                                                                                        def value_1485():
                                                                                            nonlocal local_t2p_l40_8779ef86a9_265
                                                                                            with _roots.heap.statement_context:
                                                                                                with _roots.heap.scope_context:
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1486 = local_t2p_l81_ac80d6242e_1310.get()
                                                                                                        _stmt_stack[-1].append(value_1486)
                                                                                                        value_1487 = _Cell(value_1486)
                                                                                                        _stmt_stack[-1].append(value_1487)
                                                                                                        value_1488 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1487)
                                                                                                        _stmt_stack[-1].append(value_1488)
                                                                                                        value_1489 = _Cell(value_1488)
                                                                                                        _stmt_stack[-1].append(value_1489)
                                                                                                        value_1490 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_1489)
                                                                                                        _stmt_stack[-1].append(value_1490)
                                                                                                        local_t2p_l93_bae8f70828_1490 = _roots.bind(_Cell(value_1490))
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1492 = local_t2p_l93_bae8f70828_1490.get()
                                                                                                        _stmt_stack[-1].append(value_1492)
                                                                                                        value_1493 = _Cell(value_1492)
                                                                                                        _stmt_stack[-1].append(value_1493)
                                                                                                        value_1494 = _Cell(0.0)
                                                                                                        _stmt_stack[-1].append(value_1494)
                                                                                                        value_1495 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1493, value_1494)
                                                                                                        local_t2p_l94_457d2acd90_1495 = value_1495
                                                                                                    with _roots.heap.statement_context:
                                                                                                        value_1497 = None
                                                                                                        try:
                                                                                                            try:
                                                                                                                with _roots.heap.statement_context:
                                                                                                                    while True:
                                                                                                                        try:
                                                                                                                            value_1499 = local_t2p_l94_457d2acd90_1495
                                                                                                                            value_1500 = value_1499 >= 0.0
                                                                                                                            value_1501 = value_1500
                                                                                                                        finally:
                                                                                                                            if _stmt_heap.tables:
                                                                                                                                _stmt_heap.work += 1
                                                                                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                    _stmt_heap.collect()
                                                                                                                        if not value_1501:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.scope_context:
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_1502 = local_t2p_l93_bae8f70828_1490.get()
                                                                                                                                    _stmt_stack[-1].append(value_1502)
                                                                                                                                    value_1503 = _Cell(value_1502)
                                                                                                                                    _stmt_stack[-1].append(value_1503)
                                                                                                                                    value_1504 = local_t2p_l94_457d2acd90_1495
                                                                                                                                    value_1505 = _Cell(value_1504)
                                                                                                                                    _stmt_stack[-1].append(value_1505)
                                                                                                                                    value_1506 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_1503, value_1505)
                                                                                                                                    _stmt_stack[-1].append(value_1506)
                                                                                                                                    local_t2p_l95_83189293b8_1506 = _roots.bind(_Cell(value_1506))
                                                                                                                                with _roots.heap.statement_context:
                                                                                                                                    value_1508 = local_t2p_l22_ac72df1520_17.get()
                                                                                                                                    _stmt_stack[-1].append(value_1508)
                                                                                                                                    value_1509 = _Cell(value_1508)
                                                                                                                                    _stmt_stack[-1].append(value_1509)
                                                                                                                                    value_1510 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1509)
                                                                                                                                    _stmt_stack[-1].append(value_1510)
                                                                                                                                    value_1511 = _Cell(value_1510)
                                                                                                                                    _stmt_stack[-1].append(value_1511)
                                                                                                                                    value_1512 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                                                                                    _stmt_stack[-1].append(value_1512)
                                                                                                                                    value_1513 = _Cell(value_1512)
                                                                                                                                    _stmt_stack[-1].append(value_1513)
                                                                                                                                    def value_1514():
                                                                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l94_457d2acd90_1495
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            try:
                                                                                                                                                value_1515 = local_t2p_l95_83189293b8_1506.get()
                                                                                                                                                value_1516 = _Cell(value_1515)
                                                                                                                                                value_1517 = _Vector([value_1516], 1)
                                                                                                                                                local_t2p_l96_15cb31a92e_1517 = _roots.bind(_Cell(value_1517))
                                                                                                                                            finally:
                                                                                                                                                if _stmt_heap.tables:
                                                                                                                                                    _stmt_heap.work += 1
                                                                                                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                                                                                        _stmt_heap.collect()
                                                                                                                                            value_1519 = _roots.keep(local_t2p_l96_15cb31a92e_1517)
                                                                                                                                            value_1520 = value_1519
                                                                                                                                        return value_1520
                                                                                                                                    value_1521 = _roots.keep(value_1514())
                                                                                                                                    value_1522 = _Cell(value_1521)
                                                                                                                                    _stmt_stack[-1].append(value_1522)
                                                                                                                                    value_1523 = _Cell("check")
                                                                                                                                    _stmt_stack[-1].append(value_1523)
                                                                                                                                    value_1524 = _Cell(True)
                                                                                                                                    _stmt_stack[-1].append(value_1524)
                                                                                                                                    value_1525 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1511, value_1513, value_1522, value_1523, value_1524)
                                                                                                                                    _stmt_stack[-1].append(value_1525)
                                                                                                                        except _Continue:
                                                                                                                            pass
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                                        try:
                                                                                                                            with _roots.heap.statement_context:
                                                                                                                                value_1526 = local_t2p_l93_bae8f70828_1490.get()
                                                                                                                                _stmt_stack[-1].append(value_1526)
                                                                                                                                value_1527 = _Cell(value_1526)
                                                                                                                                _stmt_stack[-1].append(value_1527)
                                                                                                                                value_1528 = local_t2p_l94_457d2acd90_1495
                                                                                                                                value_1529 = value_1528 + 1.0
                                                                                                                                value_1530 = _Cell(value_1529)
                                                                                                                                _stmt_stack[-1].append(value_1530)
                                                                                                                                value_1531 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_1527, value_1530)
                                                                                                                                local_t2p_l94_457d2acd90_1495 = value_1531
                                                                                                                        except _Continue:
                                                                                                                            continue
                                                                                                                        except _Break:
                                                                                                                            break
                                                                                                            except _Thrown as value_1498:
                                                                                                                if value_1498.type_key == "_exception_e18b50ad06c684":
                                                                                                                    with _roots.heap.scope_context:
                                                                                                                        local_t2p_l97_710aa6b62f_1531 = _roots.bind(_Cell(value_1498.value))
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_1533 = None
                                                                                                                            try:
                                                                                                                                try:
                                                                                                                                    def value_1535():
                                                                                                                                        nonlocal local_t2p_l40_8779ef86a9_265, local_t2p_l94_457d2acd90_1495
                                                                                                                                        with _roots.heap.statement_context:
                                                                                                                                            value_1536 = local_t2p_l93_bae8f70828_1490.get()
                                                                                                                                            _stmt_stack[-1].append(value_1536)
                                                                                                                                            value_1537 = _Cell(value_1536)
                                                                                                                                            _stmt_stack[-1].append(value_1537)
                                                                                                                                            value_1538 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1537)
                                                                                                                                    value_1535()
                                                                                                                                except _Thrown as value_1534:
                                                                                                                                    if value_1534.type_key == "_exception_e18b50ad06c684":
                                                                                                                                        with _roots.heap.scope_context:
                                                                                                                                            local_t2p_l98_fb80d8a83a_1538 = _roots.bind(_Cell(value_1534.value))
                                                                                                                                    else:
                                                                                                                                        raise
                                                                                                                            except BaseException as value_1534:
                                                                                                                                value_1533 = value_1534
                                                                                                                            if not isinstance(value_1533, (_Exit, _Abort)):
                                                                                                                                try:
                                                                                                                                    with _Unwinding(state, value_1533):
                                                                                                                                        pass
                                                                                                                                except BaseException as value_1534:
                                                                                                                                    value_1533 = value_1534
                                                                                                                            if value_1533 is not None:
                                                                                                                                raise value_1533
                                                                                                                        with _roots.heap.statement_context:
                                                                                                                            value_1540 = local_t2p_l97_710aa6b62f_1531.get()
                                                                                                                            _stmt_stack[-1].append(value_1540)
                                                                                                                            raise _Thrown("_exception_e18b50ad06c684", value_1540, True)
                                                                                                                else:
                                                                                                                    raise
                                                                                                        except BaseException as value_1498:
                                                                                                            value_1497 = value_1498
                                                                                                        if not isinstance(value_1497, (_Exit, _Abort)):
                                                                                                            try:
                                                                                                                with _Unwinding(state, value_1497):
                                                                                                                    with _roots.heap.statement_context:
                                                                                                                        value_1541 = local_t2p_l93_bae8f70828_1490.get()
                                                                                                                        _stmt_stack[-1].append(value_1541)
                                                                                                                        value_1542 = _Cell(value_1541)
                                                                                                                        _stmt_stack[-1].append(value_1542)
                                                                                                                        value_1543 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_1542)
                                                                                                            except BaseException as value_1498:
                                                                                                                value_1497 = value_1498
                                                                                                        if value_1497 is not None:
                                                                                                            raise value_1497
                                                                                        value_1485()
                                                                                    else:
                                                                                        pass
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
                                        value_1275()
                                    else:
                                        pass
                            except _Thrown as value_268:
                                if value_268.type_key == "_exception_55d266cb52e392":
                                    with _roots.heap.scope_context:
                                        local_t2p_l99_92f082e013_1543 = _roots.bind(_Cell(value_268.value))
                                else:
                                    raise
                        except BaseException as value_268:
                            value_267 = value_268
                        if not isinstance(value_267, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_267):
                                    pass
                            except BaseException as value_268:
                                value_267 = value_268
                        if value_267 is not None:
                            raise value_267
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_1545 = local_t2p_l18_8601e4b9fd_4.get()
                        local_t2p_l100_b145b592de_1545 = value_1545
                        _roots.scopes[-1].append(local_t2p_l100_b145b592de_1545)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_1547 = local_t2p_l100_b145b592de_1545
                        value_1548 = _Cell(value_1547)
                        _stmt_stack[-1].append(value_1548)
                        value_1549 = "delete"
                        value_1550 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1549,))
                        _stmt_stack[-1].append(value_1550)
                        value_1551 = _Cell(value_1550)
                        _stmt_stack[-1].append(value_1551)
                        value_1552 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1548, value_1551)
                        _stmt_stack[-1].append(value_1552)
                        local_t2p_l101_11840e347f_1552 = value_1552
                        _roots.scopes[-1].append(local_t2p_l101_11840e347f_1552)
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
                        value_1554 = local_t2p_l100_b145b592de_1545
                        value_1555 = _Cell(value_1554)
                        _stmt_stack[-1].append(value_1555)
                        value_1556 = local_t2p_l101_11840e347f_1552
                        value_1557 = _Cell(value_1556)
                        _stmt_stack[-1].append(value_1557)
                        value_1558 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1555, value_1557)
                        _stmt_stack[-1].append(value_1558)
                        local_t2p_l102_cfdbf1cea5_1558 = value_1558
                        _roots.scopes[-1].append(local_t2p_l102_cfdbf1cea5_1558)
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
                    value_1560 = local_t2p_l102_cfdbf1cea5_1558
                    value_1561 = _Cell(value_1560)
                    _stmt_stack[-1].append(value_1561)
                    value_1562 = local_t2p_l100_b145b592de_1545
                    value_1563 = _Cell(value_1562)
                    _stmt_stack[-1].append(value_1563)
                    value_1564 = local_t2p_l101_11840e347f_1552
                    value_1565 = _Cell(value_1564)
                    _stmt_stack[-1].append(value_1565)
                    with _roots.heap.scope_context:
                        try:
                            value_1566 = local_t2p_l17_abcbcd630c_3.get()
                            value_1567 = _Cell(value_1566)
                            value_1568 = _Vector([value_1567], 1)
                            local_t2p_l103_c6600a5705_1568 = _roots.bind(_Cell(value_1568))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_1570 = _roots.keep(local_t2p_l103_c6600a5705_1568)
                        value_1571 = value_1570
                    value_1572 = _Cell(value_1571)
                    _stmt_stack[-1].append(value_1572)
                    value_1573 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1561, value_1563, value_1565, value_1572)
                    _stmt_stack[-1].append(value_1573)
                    value_1574 = value_1573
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
                value_1575 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:6008")
                _stmt_stack[-1].append(value_1575)
                value_1576 = _Cell("settle")
                _stmt_stack[-1].append(value_1576)
                value_1577 = _Cell(2.0)
                _stmt_stack[-1].append(value_1577)
                value_1578 = _Cell("function settle(inst, answer) {\n    if (answer !== ASSUMED)\n        recursive.set(inst, answer === PROVEN);\n    return answer;\n}")
                _stmt_stack[-1].append(value_1578)
                value_1579 = _Cell(True)
                _stmt_stack[-1].append(value_1579)
                value_1580 = _Cell(True)
                _stmt_stack[-1].append(value_1580)
                def value_1581():
                    def invoke(argument0, argument1, argument2, argument3):
                        return fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_1581()
                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf), (state, ))
                value_1582 = _roots.keep(value_1581())
                value_1583 = _Cell(value_1582)
                _stmt_stack[-1].append(value_1583)
                value_1584 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1575, value_1576, value_1577, value_1578, value_1579, value_1580, value_1583)
                _stmt_stack[-1].append(value_1584)
                value_1585 = _Cell(value_1584)
                _stmt_stack[-1].append(value_1585)
                value_1586 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1586)
                value_1587 = _Cell(value_1586)
                _stmt_stack[-1].append(value_1587)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_1588 = local_t2p_l17_abcbcd630c_3.get()
                        _stmt_stack[-1].append(value_1588)
                        value_1589 = _Cell(value_1588)
                        _stmt_stack[-1].append(value_1589)
                        value_1590 = local_t2p_l21_5df930dc86_13
                        value_1591 = _Cell(value_1590)
                        _stmt_stack[-1].append(value_1591)
                        value_1592 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1591)
                        _stmt_stack[-1].append(value_1592)
                        value_1593 = _Cell(value_1592)
                        _stmt_stack[-1].append(value_1593)
                        value_1594 = _roots.keep(_Vector([value_1589, value_1593], 2))
                        local_t2p_l104_7e36effbcb_1594 = _roots.bind(_Cell(value_1594))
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
                    value_1596 = _roots.keep(local_t2p_l104_7e36effbcb_1594)
                    value_1597 = value_1596
                value_1598 = _Cell(value_1597)
                _stmt_stack[-1].append(value_1598)
                value_1599 = _Cell("settle")
                _stmt_stack[-1].append(value_1599)
                value_1600 = _Cell(True)
                _stmt_stack[-1].append(value_1600)
                value_1601 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1585, value_1587, value_1598, value_1599, value_1600)
                _stmt_stack[-1].append(value_1601)
                raise _Return(value_1601)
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
                value_1602 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_1602)
                raise _Return(value_1602)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a = False
def fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a(state, local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a, unit_232313f05355, unit_2b68c174cbd6, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_9cf40e83cb9a, unit_d79bc5f7d0bd, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_7 as unit_2b68c174cbd6
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1cc304c85a = True
    with state._heap.frame(state, (local_t2p_l114_c1b047f1d0_0, local_t2p_l115_7d3eede67d_1, local_t2p_l116_1b5eaeac14_2, local_t2p_l117_eddef7ff3e_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_memoizer_js:996")
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell("isRecursive")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(3.0)
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell("function isRecursive(inst, stack, resolve) {\n    const cached = recursive.get(inst);\n    if (cached !== undefined)\n        return cached ? PROVEN : NONE;\n    // Relative to the walk in progress, so not cached.\n    if (stack.has(inst))\n        return PROVEN;\n    stack.add(inst);\n    let result = NONE;\n    const check = (child) => {\n        if (result !== PROVEN && child?._zod) {\n            const answer = isRecursive(child, stack, resolve);\n            if (answer > result)\n                result = answer;\n        }\n    };\n    // `Reflect.ownKeys` rather than `Object.keys`, so a cycle through a declared symbol key is still seen\n    const shape = (sh, spread) => {\n        let answer = NONE;\n        for (const key of Reflect.ownKeys(sh)) {\n            const desc = Object.getOwnPropertyDescriptor(sh, key);\n            // an object resolves its shape by spread, so a key it does not enumerate is never parsed; `z.properties` reads every own key and so keeps them all\n            if (spread && !desc.enumerable)\n                continue;\n            // resolving runs user code, and a factory mints a fresh subtree per read, so an edge the walk can't follow counts as a cycle\n            const child = desc.get ? ASSUMED : desc.value?._zod ? isRecursive(desc.value, stack, resolve) : NONE;\n            if (child > answer)\n                answer = child;\n        }\n        return answer;\n    };\n    const merge = (answer) => {\n        if (answer > result)\n            result = answer;\n    };\n    const def = inst._zod.def;\n    const kind = def.type;\n    switch (kind) {\n        case \"object\": {\n            const raw = util.rawShape(def);\n            // a def with no raw shape answers `shape` from an accessor of its own, and running that can mint a whole fresh subtree\n            merge(raw ? shape(raw, true) : ASSUMED);\n            check(def.catchall);\n            break;\n        }\n        case \"array\":\n            check(def.element);\n            break;\n        case \"tuple\":\n            for (const el of def.items)\n                check(el);\n            check(def.rest);\n            break;\n        case \"record\":\n        case \"map\":\n            check(def.keyType);\n            check(def.valueType);\n            break;\n        case \"set\":\n            check(def.valueType);\n            break;\n        case \"union\":\n            for (const el of def.options)\n                check(el);\n            break;\n        case \"intersection\":\n            check(def.left);\n            check(def.right);\n            break;\n        case \"optional\":\n        case \"nullable\":\n        case \"default\":\n        case \"prefault\":\n        case \"catch\":\n        case \"readonly\":\n        case \"nonoptional\":\n        case \"promise\":\n        case \"success\":\n            check(def.innerType);\n            break;\n        case \"pipe\":\n            check(def.in);\n            check(def.out);\n            break;\n        case \"function\":\n            check(def.input);\n            check(def.output);\n            break;\n        // `$ZodLazy` caches its inner on the def, so a resolved edge is followed exactly\n        case \"lazy\": {\n            const inner = def._cachedInner ?? (resolve ? inst._zod.innerType : undefined);\n            // walked with resolution off: one hop sees past the deferral, and a lazy that yields only another unresolved lazy is generative, so it stops there\n            merge(inner ? isRecursive(inner, stack, false) : ASSUMED);\n            break;\n        }\n        // a leaf by choice: `parts` are regex fragments, not data positions\n        case \"template_literal\":\n        // leaves\n        case \"string\":\n        case \"number\":\n        case \"int\":\n        case \"boolean\":\n        case \"bigint\":\n        case \"symbol\":\n        case \"undefined\":\n        case \"null\":\n        case \"void\":\n        case \"never\":\n        case \"any\":\n        case \"unknown\":\n        case \"date\":\n        case \"nan\":\n        case \"enum\":\n        case \"literal\":\n        case \"file\":\n        case \"transform\":\n        case \"custom\":\n            break;\n        default: {\n            // a new built-in kind becomes a compile error here\n            kind;\n            // a user-defined kind can still hold children, and only its author knows where, so fall back to scanning the def — skipping accessors, since reading one can run user code\n            for (const key in def) {\n                const desc = Object.getOwnPropertyDescriptor(def, key);\n                if (!desc || desc.get)\n                    continue;\n                const value = desc.value;\n                if (!value || typeof value !== \"object\")\n                    continue;\n                if (value._zod)\n                    check(value);\n                else if (Array.isArray(value))\n                    for (const el of value)\n                        check(el);\n            }\n        }\n    }\n    stack.delete(inst);\n    return settle(inst, result);\n}")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(True)
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(True)
                _stmt_stack[-1].append(value_10)
                def value_11():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_11()
                    return _Function(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7, invoke, clone, state._function_code(unit_2b68c174cbd6.fn____npm_cache_packages_e149b34141797f1bdf_f463f8a4a7), (state, ))
                value_12 = _roots.keep(value_11())
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_5, value_6, value_7, value_8, value_9, value_10, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_18 = local_t2p_l117_eddef7ff3e_3.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("Set")
                        _stmt_stack[-1].append(value_20)
                        value_21 = _Cell(True)
                        _stmt_stack[-1].append(value_21)
                        value_22 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_20, value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        with _roots.heap.scope_context:
                            try:
                                value_24 = _Vector([], 0)
                                local_t2p_l118_0f6ac37989_24 = _roots.bind(_Cell(value_24))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_26 = _roots.keep(local_t2p_l118_0f6ac37989_24)
                            value_27 = value_26
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_23, value_28)
                        _stmt_stack[-1].append(value_29)
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = True
                        value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_31,))
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_19, value_30, value_33], 3))
                        local_t2p_l119_ee62bc8e3f_34 = _roots.bind(_Cell(value_34))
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
                    value_36 = _roots.keep(local_t2p_l119_ee62bc8e3f_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("isRecursive")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_15, value_17, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = state.global____npm_cache_packages_e149b34141797f1bdf_39a64324ee.get()
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell("NONE")
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_44, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_42, value_47)
                value_49 = not (value_48)
                value_50 = value_49
                value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_50,))
                _stmt_stack[-1].append(value_51)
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
            try:
                value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_52)
                return value_52
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf = False
def fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf(state, local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf, unit_5ab74dba4ee6, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf:
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_1 as unit_5ab74dba4ee6
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_fe763bfdcf = True
    with state._heap.frame(state, (local_t2p_l257_5f50f1db47_0, local_t2p_l258_e93f55970c_1, local_t2p_l259_a965fa378c_2, local_t2p_l260_14554628c3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l258_e93f55970c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l260_14554628c3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l257_5f50f1db47_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l260_14554628c3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l260_14554628c3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_5ab74dba4ee6.fn____npm_cache_packages_e149b34141797f1bdf_ab04e04d88(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a = False
def fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a(state, local_t2p_l506_edb8dfdf9f_0, local_t2p_l507_974132fc1e_1, local_t2p_l508_c00033ee7a_2, local_t2p_l509_30ff9f5cf5_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a, unit_c5fed1039dd5, unit_e16f2e2f8f5c
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.memoizer_1af7200af7.functions import part_4 as unit_e16f2e2f8f5c
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f5b69f9e8a = True
    with state._heap.frame(state, (local_t2p_l506_edb8dfdf9f_0, local_t2p_l507_974132fc1e_1, local_t2p_l508_c00033ee7a_2, local_t2p_l509_30ff9f5cf5_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l509_30ff9f5cf5_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l506_edb8dfdf9f_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l507_974132fc1e_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l508_c00033ee7a_2.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l509_30ff9f5cf5_3.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(0.0)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_e16f2e2f8f5c.fn____npm_cache_packages_e149b34141797f1bdf_be5d8c703e(state, value_6, value_8, value_10, value_12, value_17)
                _stmt_stack[-1].append(value_18)
                _roots.operands[0].append(value_18)
                return value_18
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865 = False
def fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865(state):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865:
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_4b445d4865 = True
    with state._heap.frame(state, ()) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_1 = _Cell("ASSUMED")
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
