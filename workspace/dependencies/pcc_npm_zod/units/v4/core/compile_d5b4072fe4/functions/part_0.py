# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4 = False
def fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4(state, local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_23f99d97f4 = True
    with state._heap.frame(state, (local_t2p_l505_c54c4e8bce_0, local_t2p_l506_edb8dfdf9f_1, local_t2p_l507_974132fc1e_2, local_t2p_l508_c00033ee7a_3, local_t2p_l509_30ff9f5cf5_4, local_t2p_l510_f728cb540b_5, local_t2p_l511_fda375da5f_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("shape")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l512_06d1e42187_10 = _roots.bind(_Cell(value_10))
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = local_t2p_l510_f728cb540b_5.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell("when")
                _stmt_stack[-1].append(value_14)
                value_15 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_16)
                if value_17:
                    _stmt_stack.append([])
                    try:
                        value_18 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_19, value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        with _roots.heap.scope_context:
                            try:
                                value_23 = "check with a custom \"when\" condition"
                                value_24 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_23,))
                                value_25 = _Cell(value_24)
                                value_26 = _Vector([value_25], 1)
                                local_t2p_l513_e75f8ec5d5_26 = _roots.bind(_Cell(value_26))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_28 = _roots.keep(local_t2p_l513_e75f8ec5d5_26)
                            value_29 = value_28
                        value_30 = _Cell(value_29)
                        _stmt_stack[-1].append(value_30)
                        value_31 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_22, value_30)
                        _stmt_stack[-1].append(value_31)
                        raise _Thrown("_exception_e18b50ad06c684", value_31, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_32 = local_t2p_l508_c00033ee7a_3.get()
                        local_t2p_l514_a1b60fd3d9_32 = value_32
                        _roots.scopes[-1].append(local_t2p_l514_a1b60fd3d9_32)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_34 = local_t2p_l514_a1b60fd3d9_32
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = "write"
                        value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell(value_37)
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_35, value_38)
                        _stmt_stack[-1].append(value_39)
                        local_t2p_l515_5a7553e71f_39 = value_39
                        _roots.scopes[-1].append(local_t2p_l515_5a7553e71f_39)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_41 = local_t2p_l514_a1b60fd3d9_32
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = local_t2p_l515_5a7553e71f_39
                        value_44 = _Cell(value_43)
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_42, value_44)
                        _stmt_stack[-1].append(value_45)
                        local_t2p_l516_ae30b01bc5_45 = value_45
                        _roots.scopes[-1].append(local_t2p_l516_ae30b01bc5_45)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_47 = local_t2p_l516_ae30b01bc5_45
                    value_48 = _Cell(value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = local_t2p_l514_a1b60fd3d9_32
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = local_t2p_l515_5a7553e71f_39
                    value_52 = _Cell(value_51)
                    _stmt_stack[-1].append(value_52)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_53 = "if ("
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = local_t2p_l511_fda375da5f_6.get()
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = " == null) return INVALID;"
                            value_61 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_60,))
                            _stmt_stack[-1].append(value_61)
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_59, value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_55, value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = _roots.keep(_Vector([value_66], 1))
                            local_t2p_l517_0d317d136f_67 = _roots.bind(_Cell(value_67))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_69 = _roots.keep(local_t2p_l517_0d317d136f_67)
                        value_70 = value_69
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_48, value_50, value_52, value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = value_72
            except (_Return, _Thrown) as _stmt_error:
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
                value_74 = local_t2p_l512_06d1e42187_10.get()
                _stmt_stack[-1].append(value_74)
                value_75 = _Cell(value_74)
                _stmt_stack[-1].append(value_75)
                value_76 = local_t2p_l510_f728cb540b_5.get()
                _stmt_stack[-1].append(value_76)
                value_77 = _Cell(value_76)
                _stmt_stack[-1].append(value_77)
                value_78 = _Cell("shape")
                _stmt_stack[-1].append(value_78)
                value_79 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_77, value_78)
                _stmt_stack[-1].append(value_79)
                value_80 = _Cell(value_79)
                _stmt_stack[-1].append(value_80)
                value_81 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_75, value_80)
            except (_Return, _Thrown) as _stmt_error:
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
                                value_82 = _Cell("Reflect")
                                _stmt_stack[-1].append(value_82)
                                value_83 = _Cell(True)
                                _stmt_stack[-1].append(value_83)
                                value_84 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_82, value_83)
                                _stmt_stack[-1].append(value_84)
                                local_t2p_l518_0660c091ee_84 = value_84
                                _roots.scopes[-1].append(local_t2p_l518_0660c091ee_84)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_86 = local_t2p_l518_0660c091ee_84
                                value_87 = _Cell(value_86)
                                _stmt_stack[-1].append(value_87)
                                value_88 = "ownKeys"
                                value_89 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_88,))
                                _stmt_stack[-1].append(value_89)
                                value_90 = _Cell(value_89)
                                _stmt_stack[-1].append(value_90)
                                value_91 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_87, value_90)
                                _stmt_stack[-1].append(value_91)
                                local_t2p_l519_8cffd8b1b1_91 = value_91
                                _roots.scopes[-1].append(local_t2p_l519_8cffd8b1b1_91)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_93 = local_t2p_l518_0660c091ee_84
                                value_94 = _Cell(value_93)
                                _stmt_stack[-1].append(value_94)
                                value_95 = local_t2p_l519_8cffd8b1b1_91
                                value_96 = _Cell(value_95)
                                _stmt_stack[-1].append(value_96)
                                value_97 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_94, value_96)
                                _stmt_stack[-1].append(value_97)
                                local_t2p_l520_24a0ed1c81_97 = value_97
                                _roots.scopes[-1].append(local_t2p_l520_24a0ed1c81_97)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_99 = local_t2p_l520_24a0ed1c81_97
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = local_t2p_l518_0660c091ee_84
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l519_8cffd8b1b1_91
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_105 = local_t2p_l512_06d1e42187_10.get()
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell(value_105)
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _roots.keep(_Vector([value_108], 1))
                                    local_t2p_l521_fb7dbd9e24_109 = _roots.bind(_Cell(value_109))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_111 = _roots.keep(local_t2p_l521_fb7dbd9e24_109)
                                value_112 = value_111
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_100, value_102, value_104, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = value_114
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l522_60f1e343f3_117 = _roots.bind(_Cell(value_117))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_119 = local_t2p_l522_60f1e343f3_117.get()
                        _stmt_stack[-1].append(value_119)
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = _Cell(0.0)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_120, value_121)
                        local_t2p_l523_dc52ff6926_122 = value_122
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_124 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_126 = local_t2p_l523_dc52ff6926_122
                                            value_127 = value_126 >= 0.0
                                            value_128 = value_127
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_128:
                                            break
                                        try:
                                            def value_129():
                                                nonlocal local_t2p_l523_dc52ff6926_122
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_130 = local_t2p_l522_60f1e343f3_117.get()
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = _Cell(value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        value_132 = local_t2p_l523_dc52ff6926_122
                                                        value_133 = _Cell(value_132)
                                                        _stmt_stack[-1].append(value_133)
                                                        value_134 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_131, value_133)
                                                        _stmt_stack[-1].append(value_134)
                                                        local_t2p_l524_fe15ee999e_134 = value_134
                                                        _roots.scopes[-1].append(local_t2p_l524_fe15ee999e_134)
                                                    with _roots.heap.statement_context:
                                                        value_136 = _Cell("keyExpr")
                                                        _stmt_stack[-1].append(value_136)
                                                        value_137 = _Cell(False)
                                                        _stmt_stack[-1].append(value_137)
                                                        value_138 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_136, value_137)
                                                        _stmt_stack[-1].append(value_138)
                                                        local_t2p_l525_a3d70e171d_138 = value_138
                                                        _roots.scopes[-1].append(local_t2p_l525_a3d70e171d_138)
                                                    with _roots.heap.statement_context:
                                                        value_140 = _Cell("inputVar")
                                                        _stmt_stack[-1].append(value_140)
                                                        value_141 = _Cell(False)
                                                        _stmt_stack[-1].append(value_141)
                                                        value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_140, value_141)
                                                        _stmt_stack[-1].append(value_142)
                                                        local_t2p_l526_573d1a5220_142 = value_142
                                                        _roots.scopes[-1].append(local_t2p_l526_573d1a5220_142)
                                                    with _roots.heap.statement_context:
                                                        value_144 = local_t2p_l525_a3d70e171d_138
                                                        value_145 = _Cell(value_144)
                                                        _stmt_stack[-1].append(value_145)
                                                        value_146 = local_t2p_l524_fe15ee999e_134
                                                        value_147 = _Cell(value_146)
                                                        _stmt_stack[-1].append(value_147)
                                                        value_148 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_147)
                                                        value_149 = value_148
                                                        value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                                                        _stmt_stack[-1].append(value_150)
                                                        value_151 = _Cell(value_150)
                                                        _stmt_stack[-1].append(value_151)
                                                        value_152 = "symbol"
                                                        value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                                                        _stmt_stack[-1].append(value_153)
                                                        value_154 = _Cell(value_153)
                                                        _stmt_stack[-1].append(value_154)
                                                        value_155 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_151, value_154)
                                                        value_156 = value_155
                                                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_156,))
                                                        _stmt_stack[-1].append(value_157)
                                                        value_158 = _Cell(value_157)
                                                        _stmt_stack[-1].append(value_158)
                                                        value_159 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_158)
                                                        if value_159:
                                                            value_161 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10185")
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = _Cell("addConstant")
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = _Cell("function addConstant(ctx, value) {\n    // Check if we already have this constant\n    for (const [name, v] of ctx.constants) {\n        if (v === value)\n            return name;\n    }\n    const name = `c${ctx.constantCounter++}`;\n    ctx.constants.set(name, value);\n    return name;\n}")
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(True)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = _Cell(True)
                                                            _stmt_stack[-1].append(value_166)
                                                            def value_167():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_167()
                                                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd), (state, ))
                                                            value_168 = _roots.keep(value_167())
                                                            value_169 = _Cell(value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_161, value_162, value_163, value_164, value_165, value_166, value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_174 = local_t2p_l509_30ff9f5cf5_4.get()
                                                                    value_175 = _Cell(value_174)
                                                                    value_176 = local_t2p_l524_fe15ee999e_134
                                                                    value_177 = _Cell(value_176)
                                                                    value_178 = _Vector([value_175, value_177], 2)
                                                                    local_t2p_l527_e0c5459c24_178 = _roots.bind(_Cell(value_178))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_180 = _roots.keep(local_t2p_l527_e0c5459c24_178)
                                                                value_181 = value_180
                                                            value_182 = _Cell(value_181)
                                                            _stmt_stack[-1].append(value_182)
                                                            value_183 = _Cell("addConstant")
                                                            _stmt_stack[-1].append(value_183)
                                                            value_184 = _Cell(True)
                                                            _stmt_stack[-1].append(value_184)
                                                            value_185 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_171, value_173, value_182, value_183, value_184)
                                                            _stmt_stack[-1].append(value_185)
                                                            value_160 = value_185
                                                        else:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_186 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_187)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    local_t2p_l528_c499f3437c_188 = value_188
                                                                    _roots.scopes[-1].append(local_t2p_l528_c499f3437c_188)
                                                                with _roots.heap.statement_context:
                                                                    value_190 = local_t2p_l528_c499f3437c_188
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = "esc"
                                                                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_191, value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    local_t2p_l529_e1ecbfe862_195 = value_195
                                                                    _roots.scopes[-1].append(local_t2p_l529_e1ecbfe862_195)
                                                                with _roots.heap.statement_context:
                                                                    value_197 = local_t2p_l528_c499f3437c_188
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = local_t2p_l529_e1ecbfe862_195
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_198, value_200)
                                                                    _stmt_stack[-1].append(value_201)
                                                                    local_t2p_l530_ba9203539e_201 = value_201
                                                                    _roots.scopes[-1].append(local_t2p_l530_ba9203539e_201)
                                                                value_203 = local_t2p_l530_ba9203539e_201
                                                                value_204 = _Cell(value_203)
                                                                _stmt_stack[-1].append(value_204)
                                                                value_205 = local_t2p_l528_c499f3437c_188
                                                                value_206 = _Cell(value_205)
                                                                _stmt_stack[-1].append(value_206)
                                                                value_207 = local_t2p_l529_e1ecbfe862_195
                                                                value_208 = _Cell(value_207)
                                                                _stmt_stack[-1].append(value_208)
                                                                with _roots.heap.scope_context:
                                                                    try:
                                                                        value_209 = local_t2p_l524_fe15ee999e_134
                                                                        value_210 = _Cell(value_209)
                                                                        value_211 = _Vector([value_210], 1)
                                                                        local_t2p_l531_fc838e851f_211 = _roots.bind(_Cell(value_211))
                                                                    finally:
                                                                        if _stmt_heap.tables:
                                                                            _stmt_heap.work += 1
                                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                                _stmt_heap.collect()
                                                                    value_213 = _roots.keep(local_t2p_l531_fc838e851f_211)
                                                                    value_214 = value_213
                                                                value_215 = _Cell(value_214)
                                                                _stmt_stack[-1].append(value_215)
                                                                value_216 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_204, value_206, value_208, value_215)
                                                                _stmt_stack[-1].append(value_216)
                                                                value_217 = value_216
                                                            value_160 = value_217
                                                        value_218 = _Cell(value_160)
                                                        _stmt_stack[-1].append(value_218)
                                                        value_219 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_145, value_218)
                                                    with _roots.heap.statement_context:
                                                        value_220 = local_t2p_l526_573d1a5220_142
                                                        value_221 = _Cell(value_220)
                                                        _stmt_stack[-1].append(value_221)
                                                        value_222 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                                                        _stmt_stack[-1].append(value_222)
                                                        value_223 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_223)
                                                        value_224 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_224)
                                                        value_225 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                                                        _stmt_stack[-1].append(value_225)
                                                        value_226 = _Cell(True)
                                                        _stmt_stack[-1].append(value_226)
                                                        value_227 = _Cell(True)
                                                        _stmt_stack[-1].append(value_227)
                                                        def value_228():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_228()
                                                            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                                                        value_229 = _roots.keep(value_228())
                                                        value_230 = _Cell(value_229)
                                                        _stmt_stack[-1].append(value_230)
                                                        value_231 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_222, value_223, value_224, value_225, value_226, value_227, value_230)
                                                        _stmt_stack[-1].append(value_231)
                                                        value_232 = _Cell(value_231)
                                                        _stmt_stack[-1].append(value_232)
                                                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_233)
                                                        value_234 = _Cell(value_233)
                                                        _stmt_stack[-1].append(value_234)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_235 = local_t2p_l509_30ff9f5cf5_4.get()
                                                                value_236 = _Cell(value_235)
                                                                value_237 = _Vector([value_236], 1)
                                                                local_t2p_l532_691e756ac2_237 = _roots.bind(_Cell(value_237))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_239 = _roots.keep(local_t2p_l532_691e756ac2_237)
                                                            value_240 = value_239
                                                        value_241 = _Cell(value_240)
                                                        _stmt_stack[-1].append(value_241)
                                                        value_242 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_242)
                                                        value_243 = _Cell(True)
                                                        _stmt_stack[-1].append(value_243)
                                                        value_244 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_232, value_234, value_241, value_242, value_243)
                                                        _stmt_stack[-1].append(value_244)
                                                        value_245 = _Cell(value_244)
                                                        _stmt_stack[-1].append(value_245)
                                                        value_246 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_221, value_245)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_247 = local_t2p_l508_c00033ee7a_3.get()
                                                                local_t2p_l533_ecda6dd5e5_247 = value_247
                                                                _roots.scopes[-1].append(local_t2p_l533_ecda6dd5e5_247)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_249 = local_t2p_l533_ecda6dd5e5_247
                                                                value_250 = _Cell(value_249)
                                                                _stmt_stack[-1].append(value_250)
                                                                value_251 = "write"
                                                                value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                                                _stmt_stack[-1].append(value_252)
                                                                value_253 = _Cell(value_252)
                                                                _stmt_stack[-1].append(value_253)
                                                                value_254 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_250, value_253)
                                                                _stmt_stack[-1].append(value_254)
                                                                local_t2p_l534_4bfc2a95c8_254 = value_254
                                                                _roots.scopes[-1].append(local_t2p_l534_4bfc2a95c8_254)
                                                            with _roots.heap.statement_context:
                                                                value_256 = local_t2p_l533_ecda6dd5e5_247
                                                                value_257 = _Cell(value_256)
                                                                _stmt_stack[-1].append(value_257)
                                                                value_258 = local_t2p_l534_4bfc2a95c8_254
                                                                value_259 = _Cell(value_258)
                                                                _stmt_stack[-1].append(value_259)
                                                                value_260 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_257, value_259)
                                                                _stmt_stack[-1].append(value_260)
                                                                local_t2p_l535_ce7ac7303c_260 = value_260
                                                                _roots.scopes[-1].append(local_t2p_l535_ce7ac7303c_260)
                                                            value_262 = local_t2p_l535_ce7ac7303c_260
                                                            value_263 = _Cell(value_262)
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = local_t2p_l533_ecda6dd5e5_247
                                                            value_265 = _Cell(value_264)
                                                            _stmt_stack[-1].append(value_265)
                                                            value_266 = local_t2p_l534_4bfc2a95c8_254
                                                            value_267 = _Cell(value_266)
                                                            _stmt_stack[-1].append(value_267)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_268 = "const "
                                                                    value_269 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_268,))
                                                                    _stmt_stack[-1].append(value_269)
                                                                    value_270 = _Cell(value_269)
                                                                    _stmt_stack[-1].append(value_270)
                                                                    value_271 = local_t2p_l526_573d1a5220_142
                                                                    value_272 = _Cell(value_271)
                                                                    _stmt_stack[-1].append(value_272)
                                                                    value_273 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_272)
                                                                    _stmt_stack[-1].append(value_273)
                                                                    value_274 = _Cell(value_273)
                                                                    _stmt_stack[-1].append(value_274)
                                                                    value_275 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_274)
                                                                    _stmt_stack[-1].append(value_275)
                                                                    value_276 = _Cell(value_275)
                                                                    _stmt_stack[-1].append(value_276)
                                                                    value_277 = " = "
                                                                    value_278 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_277,))
                                                                    _stmt_stack[-1].append(value_278)
                                                                    value_279 = _Cell(value_278)
                                                                    _stmt_stack[-1].append(value_279)
                                                                    value_280 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_276, value_279)
                                                                    _stmt_stack[-1].append(value_280)
                                                                    value_281 = _Cell(value_280)
                                                                    _stmt_stack[-1].append(value_281)
                                                                    value_282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_270, value_281)
                                                                    _stmt_stack[-1].append(value_282)
                                                                    value_283 = _Cell(value_282)
                                                                    _stmt_stack[-1].append(value_283)
                                                                    value_284 = local_t2p_l511_fda375da5f_6.get()
                                                                    _stmt_stack[-1].append(value_284)
                                                                    value_285 = _Cell(value_284)
                                                                    _stmt_stack[-1].append(value_285)
                                                                    value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_285)
                                                                    _stmt_stack[-1].append(value_286)
                                                                    value_287 = _Cell(value_286)
                                                                    _stmt_stack[-1].append(value_287)
                                                                    value_288 = "["
                                                                    value_289 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_288,))
                                                                    _stmt_stack[-1].append(value_289)
                                                                    value_290 = _Cell(value_289)
                                                                    _stmt_stack[-1].append(value_290)
                                                                    value_291 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_287, value_290)
                                                                    _stmt_stack[-1].append(value_291)
                                                                    value_292 = _Cell(value_291)
                                                                    _stmt_stack[-1].append(value_292)
                                                                    value_293 = local_t2p_l525_a3d70e171d_138
                                                                    value_294 = _Cell(value_293)
                                                                    _stmt_stack[-1].append(value_294)
                                                                    value_295 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_294)
                                                                    _stmt_stack[-1].append(value_295)
                                                                    value_296 = _Cell(value_295)
                                                                    _stmt_stack[-1].append(value_296)
                                                                    value_297 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_296)
                                                                    _stmt_stack[-1].append(value_297)
                                                                    value_298 = _Cell(value_297)
                                                                    _stmt_stack[-1].append(value_298)
                                                                    value_299 = "];"
                                                                    value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                                                                    _stmt_stack[-1].append(value_300)
                                                                    value_301 = _Cell(value_300)
                                                                    _stmt_stack[-1].append(value_301)
                                                                    value_302 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_298, value_301)
                                                                    _stmt_stack[-1].append(value_302)
                                                                    value_303 = _Cell(value_302)
                                                                    _stmt_stack[-1].append(value_303)
                                                                    value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_292, value_303)
                                                                    _stmt_stack[-1].append(value_304)
                                                                    value_305 = _Cell(value_304)
                                                                    _stmt_stack[-1].append(value_305)
                                                                    value_306 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_283, value_305)
                                                                    _stmt_stack[-1].append(value_306)
                                                                    value_307 = _Cell(value_306)
                                                                    _stmt_stack[-1].append(value_307)
                                                                    value_308 = _roots.keep(_Vector([value_307], 1))
                                                                    local_t2p_l536_9efe786c56_308 = _roots.bind(_Cell(value_308))
                                                                value_310 = _roots.keep(local_t2p_l536_9efe786c56_308)
                                                                value_311 = value_310
                                                            value_312 = _Cell(value_311)
                                                            _stmt_stack[-1].append(value_312)
                                                            value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_263, value_265, value_267, value_312)
                                                            _stmt_stack[-1].append(value_313)
                                                            value_314 = value_313
                                                    with _roots.heap.statement_context:
                                                        value_315 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                                                        _stmt_stack[-1].append(value_315)
                                                        value_316 = _Cell("compileChild")
                                                        _stmt_stack[-1].append(value_316)
                                                        value_317 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_317)
                                                        value_318 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                                                        _stmt_stack[-1].append(value_318)
                                                        value_319 = _Cell(True)
                                                        _stmt_stack[-1].append(value_319)
                                                        value_320 = _Cell(True)
                                                        _stmt_stack[-1].append(value_320)
                                                        def value_321():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_321()
                                                            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                                                        value_322 = _roots.keep(value_321())
                                                        value_323 = _Cell(value_322)
                                                        _stmt_stack[-1].append(value_323)
                                                        value_324 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_315, value_316, value_317, value_318, value_319, value_320, value_323)
                                                        _stmt_stack[-1].append(value_324)
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_326)
                                                        value_327 = _Cell(value_326)
                                                        _stmt_stack[-1].append(value_327)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_328 = local_t2p_l508_c00033ee7a_3.get()
                                                                _stmt_stack[-1].append(value_328)
                                                                value_329 = _Cell(value_328)
                                                                _stmt_stack[-1].append(value_329)
                                                                value_330 = local_t2p_l509_30ff9f5cf5_4.get()
                                                                _stmt_stack[-1].append(value_330)
                                                                value_331 = _Cell(value_330)
                                                                _stmt_stack[-1].append(value_331)
                                                                value_332 = local_t2p_l512_06d1e42187_10.get()
                                                                _stmt_stack[-1].append(value_332)
                                                                value_333 = _Cell(value_332)
                                                                _stmt_stack[-1].append(value_333)
                                                                value_334 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_333)
                                                                _stmt_stack[-1].append(value_334)
                                                                value_335 = _Cell(value_334)
                                                                _stmt_stack[-1].append(value_335)
                                                                value_336 = local_t2p_l524_fe15ee999e_134
                                                                value_337 = _Cell(value_336)
                                                                _stmt_stack[-1].append(value_337)
                                                                value_338 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_335, value_337)
                                                                _stmt_stack[-1].append(value_338)
                                                                value_339 = _Cell(value_338)
                                                                _stmt_stack[-1].append(value_339)
                                                                value_340 = local_t2p_l526_573d1a5220_142
                                                                value_341 = _Cell(value_340)
                                                                _stmt_stack[-1].append(value_341)
                                                                value_342 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_341)
                                                                _stmt_stack[-1].append(value_342)
                                                                value_343 = _Cell(value_342)
                                                                _stmt_stack[-1].append(value_343)
                                                                value_344 = False
                                                                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_344,))
                                                                _stmt_stack[-1].append(value_345)
                                                                value_346 = _Cell(value_345)
                                                                _stmt_stack[-1].append(value_346)
                                                                value_347 = _roots.keep(_Vector([value_329, value_331, value_339, value_343, value_346], 5))
                                                                local_t2p_l537_b6bbef3564_347 = _roots.bind(_Cell(value_347))
                                                            value_349 = _roots.keep(local_t2p_l537_b6bbef3564_347)
                                                            value_350 = value_349
                                                        value_351 = _Cell(value_350)
                                                        _stmt_stack[-1].append(value_351)
                                                        value_352 = _Cell("compileChild")
                                                        _stmt_stack[-1].append(value_352)
                                                        value_353 = _Cell(True)
                                                        _stmt_stack[-1].append(value_353)
                                                        value_354 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_325, value_327, value_351, value_352, value_353)
                                                        _stmt_stack[-1].append(value_354)
                                            value_129()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_355():
                                                nonlocal local_t2p_l523_dc52ff6926_122
                                                _stmt_stack.append([])
                                                try:
                                                    value_356 = local_t2p_l522_60f1e343f3_117.get()
                                                    _stmt_stack[-1].append(value_356)
                                                    value_357 = _Cell(value_356)
                                                    _stmt_stack[-1].append(value_357)
                                                    value_358 = local_t2p_l523_dc52ff6926_122
                                                    value_359 = value_358 + 1.0
                                                    value_360 = _Cell(value_359)
                                                    _stmt_stack[-1].append(value_360)
                                                    value_361 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_357, value_360)
                                                    local_t2p_l523_dc52ff6926_122 = value_361
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_355()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_125:
                                if value_125.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l538_5b7157ca52_361 = _roots.bind(_Cell(value_125.value))
                                        with _roots.heap.statement_context:
                                            value_363 = None
                                            try:
                                                try:
                                                    def value_365():
                                                        nonlocal local_t2p_l523_dc52ff6926_122
                                                        with _roots.heap.statement_context:
                                                            value_366 = local_t2p_l522_60f1e343f3_117.get()
                                                            _stmt_stack[-1].append(value_366)
                                                            value_367 = _Cell(value_366)
                                                            _stmt_stack[-1].append(value_367)
                                                            value_368 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_367)
                                                    value_365()
                                                except _Thrown as value_364:
                                                    if value_364.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l539_8d81df9e6d_368 = _roots.bind(_Cell(value_364.value))
                                                    else:
                                                        raise
                                            except BaseException as value_364:
                                                value_363 = value_364
                                            if not isinstance(value_363, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_363):
                                                        pass
                                                except BaseException as value_364:
                                                    value_363 = value_364
                                            if value_363 is not None:
                                                raise value_363
                                        _stmt_stack.append([])
                                        try:
                                            value_370 = local_t2p_l538_5b7157ca52_361.get()
                                            _stmt_stack[-1].append(value_370)
                                            raise _Thrown("_exception_e18b50ad06c684", value_370, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_125:
                            value_124 = value_125
                        if not isinstance(value_124, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_124):
                                    _stmt_stack.append([])
                                    try:
                                        value_371 = local_t2p_l522_60f1e343f3_117.get()
                                        _stmt_stack[-1].append(value_371)
                                        value_372 = _Cell(value_371)
                                        _stmt_stack[-1].append(value_372)
                                        value_373 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_372)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_125:
                                value_124 = value_125
                        if value_124 is not None:
                            raise value_124
            _stmt_stack.append([])
            try:
                value_374 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_374)
                raise _Return(value_374)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c = False
def fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c(state, local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3, local_t2p_l2196_3c6419624f_4, local_t2p_l2197_874d0bf6f4_5, local_t2p_l2198_0cc618c779_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c, unit_232313f05355, unit_2fd2b32da27f, unit_3096248fcb8f, unit_4d89f1d7a209, unit_67ea2f6cc884, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8a8341325c = True
    with state._heap.frame(state, (local_t2p_l2192_5d1ef80db9_0, local_t2p_l2193_ac1846a32d_1, local_t2p_l2194_af407fae4f_2, local_t2p_l2195_c3c4fc91dd_3, local_t2p_l2196_3c6419624f_4, local_t2p_l2197_874d0bf6f4_5, local_t2p_l2198_0cc618c779_6,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_8 = _Cell("def")
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(False)
                _stmt_stack[-1].append(value_9)
                value_10 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_8, value_9)
                _stmt_stack[-1].append(value_10)
                local_t2p_l2199_cf8cf7ed6a_10 = value_10
                _roots.scopes[-1].append(local_t2p_l2199_cf8cf7ed6a_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("inputOutput")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l2200_6ccf5f0f22_14 = value_14
                _roots.scopes[-1].append(local_t2p_l2200_6ccf5f0f22_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = local_t2p_l2199_cf8cf7ed6a_10
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l2197_874d0bf6f4_5.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("_zod")
                _stmt_stack[-1].append(value_20)
                value_21 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_19, value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell("def")
                _stmt_stack[-1].append(value_23)
                value_24 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_17, value_25)
            except (_Return, _Thrown) as _stmt_error:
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
                value_27 = local_t2p_l2200_6ccf5f0f22_14
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(4.0)
                _stmt_stack[-1].append(value_31)
                value_32 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = _Cell(True)
                _stmt_stack[-1].append(value_34)
                def value_35():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_35()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                value_36 = _roots.keep(value_35())
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_29, value_30, value_31, value_32, value_33, value_34, value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_42 = local_t2p_l2195_c3c4fc91dd_3.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = local_t2p_l2196_3c6419624f_4.get()
                        _stmt_stack[-1].append(value_44)
                        value_45 = _Cell(value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = local_t2p_l2199_cf8cf7ed6a_10
                        value_47 = _Cell(value_46)
                        _stmt_stack[-1].append(value_47)
                        value_48 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = _Cell(value_48)
                        _stmt_stack[-1].append(value_49)
                        value_50 = _Cell("in")
                        _stmt_stack[-1].append(value_50)
                        value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_49, value_50)
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = local_t2p_l2198_0cc618c779_6.get()
                        _stmt_stack[-1].append(value_53)
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = _roots.keep(_Vector([value_43, value_45, value_52, value_54], 4))
                        local_t2p_l2201_f1a41e2beb_55 = _roots.bind(_Cell(value_55))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_57 = _roots.keep(local_t2p_l2201_f1a41e2beb_55)
                    value_58 = value_57
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(True)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_39, value_41, value_59, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_28, value_63)
            except (_Return, _Thrown) as _stmt_error:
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
                value_65 = local_t2p_l2199_cf8cf7ed6a_10
                value_66 = _Cell(value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell(value_67)
                _stmt_stack[-1].append(value_68)
                value_69 = _Cell("transform")
                _stmt_stack[-1].append(value_69)
                value_70 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_68, value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = _Cell(value_70)
                _stmt_stack[-1].append(value_71)
                value_72 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_71)
                if value_72:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_73 = _Cell("transformFn")
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(False)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_73, value_74)
                            _stmt_stack[-1].append(value_75)
                            local_t2p_l2202_b1dbdc3107_75 = value_75
                            _roots.scopes[-1].append(local_t2p_l2202_b1dbdc3107_75)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_77 = _Cell("helperFn")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_77, value_78)
                            _stmt_stack[-1].append(value_79)
                            local_t2p_l2203_03124d8564_79 = value_79
                            _roots.scopes[-1].append(local_t2p_l2203_03124d8564_79)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_81 = _Cell("helperConst")
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(False)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_81, value_82)
                            _stmt_stack[-1].append(value_83)
                            local_t2p_l2204_b1cee2ea92_83 = value_83
                            _roots.scopes[-1].append(local_t2p_l2204_b1cee2ea92_83)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_85 = _Cell("transformedVar")
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(False)
                            _stmt_stack[-1].append(value_86)
                            value_87 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_85, value_86)
                            _stmt_stack[-1].append(value_87)
                            local_t2p_l2205_6b8e7f2aa9_87 = value_87
                            _roots.scopes[-1].append(local_t2p_l2205_6b8e7f2aa9_87)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_89 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87599")
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell("isAsyncFunction")
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(1.0)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell("function isAsyncFunction(fn) {\n    return (typeof fn === \"function\" &&\n        (fn.constructor.name === \"AsyncFunction\" ||\n            fn[Symbol.toStringTag] === \"AsyncFunction\"));\n}")
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(True)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(True)
                            _stmt_stack[-1].append(value_94)
                            def value_95():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_95()
                                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_4e526cf501), (state, ))
                            value_96 = _roots.keep(value_95())
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_89, value_90, value_91, value_92, value_93, value_94, value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _Cell(value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_100)
                            value_101 = _Cell(value_100)
                            _stmt_stack[-1].append(value_101)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_102 = local_t2p_l2199_cf8cf7ed6a_10
                                    value_103 = _Cell(value_102)
                                    _stmt_stack[-1].append(value_103)
                                    value_104 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_103)
                                    _stmt_stack[-1].append(value_104)
                                    value_105 = _Cell(value_104)
                                    _stmt_stack[-1].append(value_105)
                                    value_106 = _Cell("transform")
                                    _stmt_stack[-1].append(value_106)
                                    value_107 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_105, value_106)
                                    _stmt_stack[-1].append(value_107)
                                    value_108 = _Cell(value_107)
                                    _stmt_stack[-1].append(value_108)
                                    value_109 = _roots.keep(_Vector([value_108], 1))
                                    local_t2p_l2206_50b2a06aa9_109 = _roots.bind(_Cell(value_109))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_111 = _roots.keep(local_t2p_l2206_50b2a06aa9_109)
                                value_112 = value_111
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell("isAsyncFunction")
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(True)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_99, value_101, value_113, value_114, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_117)
                            if value_118:
                                _stmt_stack.append([])
                                try:
                                    value_119 = state.global____npm_cache_packages_e149b34141797f1bdf_9a949a3422.get()
                                    _stmt_stack[-1].append(value_119)
                                    value_120 = _Cell(value_119)
                                    _stmt_stack[-1].append(value_120)
                                    value_121 = _Cell("ZodCompileAsyncError")
                                    _stmt_stack[-1].append(value_121)
                                    value_122 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_120, value_121)
                                    _stmt_stack[-1].append(value_122)
                                    value_123 = _Cell(value_122)
                                    _stmt_stack[-1].append(value_123)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_124 = "z.compile: async transforms in pipes are not supported"
                                            value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                            value_126 = _Cell(value_125)
                                            value_127 = _Vector([value_126], 1)
                                            local_t2p_l2207_7e6b794f58_127 = _roots.bind(_Cell(value_127))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_129 = _roots.keep(local_t2p_l2207_7e6b794f58_127)
                                        value_130 = value_129
                                    value_131 = _Cell(value_130)
                                    _stmt_stack[-1].append(value_131)
                                    value_132 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_123, value_131)
                                    _stmt_stack[-1].append(value_132)
                                    raise _Thrown("_exception_e18b50ad06c684", value_132, True)
                                except (_Return, _Thrown) as _stmt_error:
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
                            value_133 = local_t2p_l2202_b1dbdc3107_75
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = local_t2p_l2199_cf8cf7ed6a_10
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell("transform")
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_138, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_134, value_141)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_143 = local_t2p_l2203_03124d8564_79
                            value_144 = _Cell(value_143)
                            _stmt_stack[-1].append(value_144)
                            value_145 = _Cell("helperFn")
                            _stmt_stack[-1].append(value_145)
                            value_146 = _Cell(1.0)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell("(value) => {\n            // `addIssue` has to be here: a transform reporting through it is reporting, not failing. Without it the call threw a TypeError that the old catch swallowed into a fallback, so every ctx.addIssue transform quietly lost its fast path and the real error was never visible.\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // A throw is deliberately not caught. The interpreter lets one propagate out of the whole parse; swallowing it into INVALID turned a thrown error into a merely-rejected union branch, so a later branch answered instead.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        }")
                            _stmt_stack[-1].append(value_147)
                            value_148 = _Cell(False)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(True)
                            _stmt_stack[-1].append(value_149)
                            value_150 = local_t2p_l2202_b1dbdc3107_75
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            def value_152(capture0):
                                def invoke(argument1, argument2, argument3, argument4):
                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008(state, capture0, _Cell(argument1), _Cell(argument2), _Cell(argument3), _Cell(argument4))
                                def clone():
                                    value_153 = capture0.get()
                                    value_154 = _Cell(value_153)
                                    return value_152(value_154)
                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008), (state, capture0,))
                            value_155 = _roots.keep(value_152(value_151))
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_145, value_146, value_147, value_148, value_149, value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_144, value_158)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_160 = local_t2p_l2204_b1cee2ea92_83
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10755")
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell("addUserConstant")
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(2.0)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell("function addUserConstant(ctx, fn) {\n    ctx.definite = false;\n    return addConstant(ctx, fn);\n}")
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(True)
                            _stmt_stack[-1].append(value_167)
                            def value_168():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_168()
                                return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310), (state, ))
                            value_169 = _roots.keep(value_168())
                            value_170 = _Cell(value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_162, value_163, value_164, value_165, value_166, value_167, value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = _Cell(value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_173)
                            value_174 = _Cell(value_173)
                            _stmt_stack[-1].append(value_174)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_175 = local_t2p_l2196_3c6419624f_4.get()
                                    _stmt_stack[-1].append(value_175)
                                    value_176 = _Cell(value_175)
                                    _stmt_stack[-1].append(value_176)
                                    value_177 = local_t2p_l2203_03124d8564_79
                                    value_178 = _Cell(value_177)
                                    _stmt_stack[-1].append(value_178)
                                    value_179 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_178)
                                    _stmt_stack[-1].append(value_179)
                                    value_180 = _Cell(value_179)
                                    _stmt_stack[-1].append(value_180)
                                    value_181 = _roots.keep(_Vector([value_176, value_180], 2))
                                    local_t2p_l2208_2e513eded3_181 = _roots.bind(_Cell(value_181))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_183 = _roots.keep(local_t2p_l2208_2e513eded3_181)
                                value_184 = value_183
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell("addUserConstant")
                            _stmt_stack[-1].append(value_186)
                            value_187 = _Cell(True)
                            _stmt_stack[-1].append(value_187)
                            value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_172, value_174, value_185, value_186, value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_189)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_191 = local_t2p_l2205_6b8e7f2aa9_87
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell("newVar")
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(1.0)
                            _stmt_stack[-1].append(value_195)
                            value_196 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(True)
                            _stmt_stack[-1].append(value_197)
                            value_198 = _Cell(True)
                            _stmt_stack[-1].append(value_198)
                            def value_199():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_199()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_200 = _roots.keep(value_199())
                            value_201 = _Cell(value_200)
                            _stmt_stack[-1].append(value_201)
                            value_202 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_193, value_194, value_195, value_196, value_197, value_198, value_201)
                            _stmt_stack[-1].append(value_202)
                            value_203 = _Cell(value_202)
                            _stmt_stack[-1].append(value_203)
                            value_204 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_204)
                            value_205 = _Cell(value_204)
                            _stmt_stack[-1].append(value_205)
                            with _roots.heap.scope_context:
                                try:
                                    value_206 = local_t2p_l2196_3c6419624f_4.get()
                                    value_207 = _Cell(value_206)
                                    value_208 = _Vector([value_207], 1)
                                    local_t2p_l2209_153e489c1a_208 = _roots.bind(_Cell(value_208))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_210 = _roots.keep(local_t2p_l2209_153e489c1a_208)
                                value_211 = value_210
                            value_212 = _Cell(value_211)
                            _stmt_stack[-1].append(value_212)
                            value_213 = _Cell("newVar")
                            _stmt_stack[-1].append(value_213)
                            value_214 = _Cell(True)
                            _stmt_stack[-1].append(value_214)
                            value_215 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_203, value_205, value_212, value_213, value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = _Cell(value_215)
                            _stmt_stack[-1].append(value_216)
                            value_217 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_192, value_216)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_218 = local_t2p_l2195_c3c4fc91dd_3.get()
                                    local_t2p_l2210_b4a30a906c_218 = value_218
                                    _roots.scopes[-1].append(local_t2p_l2210_b4a30a906c_218)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_220 = local_t2p_l2210_b4a30a906c_218
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = "write"
                                    value_223 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_222,))
                                    _stmt_stack[-1].append(value_223)
                                    value_224 = _Cell(value_223)
                                    _stmt_stack[-1].append(value_224)
                                    value_225 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_221, value_224)
                                    _stmt_stack[-1].append(value_225)
                                    local_t2p_l2211_88f19e068a_225 = value_225
                                    _roots.scopes[-1].append(local_t2p_l2211_88f19e068a_225)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_227 = local_t2p_l2210_b4a30a906c_218
                                    value_228 = _Cell(value_227)
                                    _stmt_stack[-1].append(value_228)
                                    value_229 = local_t2p_l2211_88f19e068a_225
                                    value_230 = _Cell(value_229)
                                    _stmt_stack[-1].append(value_230)
                                    value_231 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_228, value_230)
                                    _stmt_stack[-1].append(value_231)
                                    local_t2p_l2212_cbd54913f3_231 = value_231
                                    _roots.scopes[-1].append(local_t2p_l2212_cbd54913f3_231)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_233 = local_t2p_l2212_cbd54913f3_231
                                value_234 = _Cell(value_233)
                                _stmt_stack[-1].append(value_234)
                                value_235 = local_t2p_l2210_b4a30a906c_218
                                value_236 = _Cell(value_235)
                                _stmt_stack[-1].append(value_236)
                                value_237 = local_t2p_l2211_88f19e068a_225
                                value_238 = _Cell(value_237)
                                _stmt_stack[-1].append(value_238)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_239 = "const "
                                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _Cell(value_240)
                                        _stmt_stack[-1].append(value_241)
                                        value_242 = local_t2p_l2205_6b8e7f2aa9_87
                                        value_243 = _Cell(value_242)
                                        _stmt_stack[-1].append(value_243)
                                        value_244 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_243)
                                        _stmt_stack[-1].append(value_244)
                                        value_245 = _Cell(value_244)
                                        _stmt_stack[-1].append(value_245)
                                        value_246 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_245)
                                        _stmt_stack[-1].append(value_246)
                                        value_247 = _Cell(value_246)
                                        _stmt_stack[-1].append(value_247)
                                        value_248 = " = "
                                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                                        _stmt_stack[-1].append(value_249)
                                        value_250 = _Cell(value_249)
                                        _stmt_stack[-1].append(value_250)
                                        value_251 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_247, value_250)
                                        _stmt_stack[-1].append(value_251)
                                        value_252 = _Cell(value_251)
                                        _stmt_stack[-1].append(value_252)
                                        value_253 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_241, value_252)
                                        _stmt_stack[-1].append(value_253)
                                        value_254 = _Cell(value_253)
                                        _stmt_stack[-1].append(value_254)
                                        value_255 = local_t2p_l2204_b1cee2ea92_83
                                        value_256 = _Cell(value_255)
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_256)
                                        _stmt_stack[-1].append(value_257)
                                        value_258 = _Cell(value_257)
                                        _stmt_stack[-1].append(value_258)
                                        value_259 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_258)
                                        _stmt_stack[-1].append(value_259)
                                        value_260 = _Cell(value_259)
                                        _stmt_stack[-1].append(value_260)
                                        value_261 = "("
                                        value_262 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_261,))
                                        _stmt_stack[-1].append(value_262)
                                        value_263 = _Cell(value_262)
                                        _stmt_stack[-1].append(value_263)
                                        value_264 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_260, value_263)
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = _Cell(value_264)
                                        _stmt_stack[-1].append(value_265)
                                        value_266 = local_t2p_l2200_6ccf5f0f22_14
                                        value_267 = _Cell(value_266)
                                        _stmt_stack[-1].append(value_267)
                                        value_268 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_267)
                                        _stmt_stack[-1].append(value_268)
                                        value_269 = _Cell(value_268)
                                        _stmt_stack[-1].append(value_269)
                                        value_270 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_269)
                                        _stmt_stack[-1].append(value_270)
                                        value_271 = _Cell(value_270)
                                        _stmt_stack[-1].append(value_271)
                                        value_272 = ");"
                                        value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                        _stmt_stack[-1].append(value_273)
                                        value_274 = _Cell(value_273)
                                        _stmt_stack[-1].append(value_274)
                                        value_275 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_271, value_274)
                                        _stmt_stack[-1].append(value_275)
                                        value_276 = _Cell(value_275)
                                        _stmt_stack[-1].append(value_276)
                                        value_277 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_265, value_276)
                                        _stmt_stack[-1].append(value_277)
                                        value_278 = _Cell(value_277)
                                        _stmt_stack[-1].append(value_278)
                                        value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_254, value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = _Cell(value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _roots.keep(_Vector([value_280], 1))
                                        local_t2p_l2213_3f617efb4d_281 = _roots.bind(_Cell(value_281))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_283 = _roots.keep(local_t2p_l2213_3f617efb4d_281)
                                    value_284 = value_283
                                value_285 = _Cell(value_284)
                                _stmt_stack[-1].append(value_285)
                                value_286 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_234, value_236, value_238, value_285)
                                _stmt_stack[-1].append(value_286)
                                value_287 = value_286
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_288 = local_t2p_l2195_c3c4fc91dd_3.get()
                                    local_t2p_l2214_f5d40c78d1_288 = value_288
                                    _roots.scopes[-1].append(local_t2p_l2214_f5d40c78d1_288)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_290 = local_t2p_l2214_f5d40c78d1_288
                                    value_291 = _Cell(value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = "write"
                                    value_293 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_292,))
                                    _stmt_stack[-1].append(value_293)
                                    value_294 = _Cell(value_293)
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_291, value_294)
                                    _stmt_stack[-1].append(value_295)
                                    local_t2p_l2215_cc92003ec6_295 = value_295
                                    _roots.scopes[-1].append(local_t2p_l2215_cc92003ec6_295)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_297 = local_t2p_l2214_f5d40c78d1_288
                                    value_298 = _Cell(value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = local_t2p_l2215_cc92003ec6_295
                                    value_300 = _Cell(value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_298, value_300)
                                    _stmt_stack[-1].append(value_301)
                                    local_t2p_l2216_a79b808d12_301 = value_301
                                    _roots.scopes[-1].append(local_t2p_l2216_a79b808d12_301)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_303 = local_t2p_l2216_a79b808d12_301
                                value_304 = _Cell(value_303)
                                _stmt_stack[-1].append(value_304)
                                value_305 = local_t2p_l2214_f5d40c78d1_288
                                value_306 = _Cell(value_305)
                                _stmt_stack[-1].append(value_306)
                                value_307 = local_t2p_l2215_cc92003ec6_295
                                value_308 = _Cell(value_307)
                                _stmt_stack[-1].append(value_308)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_309 = "if ("
                                        value_310 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_309,))
                                        _stmt_stack[-1].append(value_310)
                                        value_311 = _Cell(value_310)
                                        _stmt_stack[-1].append(value_311)
                                        value_312 = local_t2p_l2205_6b8e7f2aa9_87
                                        value_313 = _Cell(value_312)
                                        _stmt_stack[-1].append(value_313)
                                        value_314 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_313)
                                        _stmt_stack[-1].append(value_314)
                                        value_315 = _Cell(value_314)
                                        _stmt_stack[-1].append(value_315)
                                        value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_315)
                                        _stmt_stack[-1].append(value_316)
                                        value_317 = _Cell(value_316)
                                        _stmt_stack[-1].append(value_317)
                                        value_318 = " === INVALID) return INVALID;"
                                        value_319 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_318,))
                                        _stmt_stack[-1].append(value_319)
                                        value_320 = _Cell(value_319)
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_317, value_320)
                                        _stmt_stack[-1].append(value_321)
                                        value_322 = _Cell(value_321)
                                        _stmt_stack[-1].append(value_322)
                                        value_323 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_311, value_322)
                                        _stmt_stack[-1].append(value_323)
                                        value_324 = _Cell(value_323)
                                        _stmt_stack[-1].append(value_324)
                                        value_325 = _roots.keep(_Vector([value_324], 1))
                                        local_t2p_l2217_917c6f84b1_325 = _roots.bind(_Cell(value_325))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_327 = _roots.keep(local_t2p_l2217_917c6f84b1_325)
                                    value_328 = value_327
                                value_329 = _Cell(value_328)
                                _stmt_stack[-1].append(value_329)
                                value_330 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_304, value_306, value_308, value_329)
                                _stmt_stack[-1].append(value_330)
                                value_331 = value_330
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_332 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                            _stmt_stack[-1].append(value_332)
                            value_333 = _Cell("generateCheck")
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(4.0)
                            _stmt_stack[-1].append(value_334)
                            value_335 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(True)
                            _stmt_stack[-1].append(value_336)
                            value_337 = _Cell(True)
                            _stmt_stack[-1].append(value_337)
                            def value_338():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_338()
                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                            value_339 = _roots.keep(value_338())
                            value_340 = _Cell(value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_332, value_333, value_334, value_335, value_336, value_337, value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = _Cell(value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_343)
                            value_344 = _Cell(value_343)
                            _stmt_stack[-1].append(value_344)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_345 = local_t2p_l2195_c3c4fc91dd_3.get()
                                    _stmt_stack[-1].append(value_345)
                                    value_346 = _Cell(value_345)
                                    _stmt_stack[-1].append(value_346)
                                    value_347 = local_t2p_l2196_3c6419624f_4.get()
                                    _stmt_stack[-1].append(value_347)
                                    value_348 = _Cell(value_347)
                                    _stmt_stack[-1].append(value_348)
                                    value_349 = local_t2p_l2199_cf8cf7ed6a_10
                                    value_350 = _Cell(value_349)
                                    _stmt_stack[-1].append(value_350)
                                    value_351 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_350)
                                    _stmt_stack[-1].append(value_351)
                                    value_352 = _Cell(value_351)
                                    _stmt_stack[-1].append(value_352)
                                    value_353 = _Cell("out")
                                    _stmt_stack[-1].append(value_353)
                                    value_354 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_352, value_353)
                                    _stmt_stack[-1].append(value_354)
                                    value_355 = _Cell(value_354)
                                    _stmt_stack[-1].append(value_355)
                                    value_356 = local_t2p_l2205_6b8e7f2aa9_87
                                    value_357 = _Cell(value_356)
                                    _stmt_stack[-1].append(value_357)
                                    value_358 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_357)
                                    _stmt_stack[-1].append(value_358)
                                    value_359 = _Cell(value_358)
                                    _stmt_stack[-1].append(value_359)
                                    value_360 = _roots.keep(_Vector([value_346, value_348, value_355, value_359], 4))
                                    local_t2p_l2218_286f39190c_360 = _roots.bind(_Cell(value_360))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_362 = _roots.keep(local_t2p_l2218_286f39190c_360)
                                value_363 = value_362
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell("generateCheck")
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell(True)
                            _stmt_stack[-1].append(value_366)
                            value_367 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_342, value_344, value_364, value_365, value_366)
                            _stmt_stack[-1].append(value_367)
                            raise _Return(value_367)
                        except (_Return, _Thrown) as _stmt_error:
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
                        value_368 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                        _stmt_stack[-1].append(value_368)
                        value_369 = _Cell("generateCheck")
                        _stmt_stack[-1].append(value_369)
                        value_370 = _Cell(4.0)
                        _stmt_stack[-1].append(value_370)
                        value_371 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                        _stmt_stack[-1].append(value_371)
                        value_372 = _Cell(True)
                        _stmt_stack[-1].append(value_372)
                        value_373 = _Cell(True)
                        _stmt_stack[-1].append(value_373)
                        def value_374():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_374()
                            return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
                        value_375 = _roots.keep(value_374())
                        value_376 = _Cell(value_375)
                        _stmt_stack[-1].append(value_376)
                        value_377 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_368, value_369, value_370, value_371, value_372, value_373, value_376)
                        _stmt_stack[-1].append(value_377)
                        value_378 = _Cell(value_377)
                        _stmt_stack[-1].append(value_378)
                        value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_379)
                        value_380 = _Cell(value_379)
                        _stmt_stack[-1].append(value_380)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_381 = local_t2p_l2195_c3c4fc91dd_3.get()
                                _stmt_stack[-1].append(value_381)
                                value_382 = _Cell(value_381)
                                _stmt_stack[-1].append(value_382)
                                value_383 = local_t2p_l2196_3c6419624f_4.get()
                                _stmt_stack[-1].append(value_383)
                                value_384 = _Cell(value_383)
                                _stmt_stack[-1].append(value_384)
                                value_385 = local_t2p_l2199_cf8cf7ed6a_10
                                value_386 = _Cell(value_385)
                                _stmt_stack[-1].append(value_386)
                                value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                                _stmt_stack[-1].append(value_387)
                                value_388 = _Cell(value_387)
                                _stmt_stack[-1].append(value_388)
                                value_389 = _Cell("out")
                                _stmt_stack[-1].append(value_389)
                                value_390 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_388, value_389)
                                _stmt_stack[-1].append(value_390)
                                value_391 = _Cell(value_390)
                                _stmt_stack[-1].append(value_391)
                                value_392 = local_t2p_l2200_6ccf5f0f22_14
                                value_393 = _Cell(value_392)
                                _stmt_stack[-1].append(value_393)
                                value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_393)
                                _stmt_stack[-1].append(value_394)
                                value_395 = _Cell(value_394)
                                _stmt_stack[-1].append(value_395)
                                value_396 = _roots.keep(_Vector([value_382, value_384, value_391, value_395], 4))
                                local_t2p_l2219_71a3c29293_396 = _roots.bind(_Cell(value_396))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_398 = _roots.keep(local_t2p_l2219_71a3c29293_396)
                            value_399 = value_398
                        value_400 = _Cell(value_399)
                        _stmt_stack[-1].append(value_400)
                        value_401 = _Cell("generateCheck")
                        _stmt_stack[-1].append(value_401)
                        value_402 = _Cell(True)
                        _stmt_stack[-1].append(value_402)
                        value_403 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_378, value_380, value_400, value_401, value_402)
                        _stmt_stack[-1].append(value_403)
                        raise _Return(value_403)
                    except (_Return, _Thrown) as _stmt_error:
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
            _stmt_stack.append([])
            try:
                value_404 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_404)
                raise _Return(value_404)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52 = False
def fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52(state, local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52, unit_232313f05355, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_bf82219f52 = True
    with state._heap.frame(state, (local_t2p_l2220_a1cb645d3d_0, local_t2p_l2221_8df52da5c4_1, local_t2p_l2222_483c1c1ad0_2, local_t2p_l2223_9cfcc964e7_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l2223_9cfcc964e7_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_6)
                        value_8 = value_7
                        value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_8,))
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell(value_9)
                        _stmt_stack[-1].append(value_10)
                        value_11 = "function"
                        value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_11,))
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_10, value_13)
                        value_15 = value_14
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        local_t2p_l2224_9f4ab76236_16 = value_16
                        _roots.scopes[-1].append(local_t2p_l2224_9f4ab76236_16)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_18 = local_t2p_l2224_9f4ab76236_16
                    value_19 = _Cell(value_18)
                    _stmt_stack[-1].append(value_19)
                    value_20 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_19)
                    if value_20:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_22 = local_t2p_l2223_9cfcc964e7_3.get()
                                _stmt_stack[-1].append(value_22)
                                value_23 = _Cell(value_22)
                                _stmt_stack[-1].append(value_23)
                                value_24 = _Cell("constructor")
                                _stmt_stack[-1].append(value_24)
                                value_25 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_23, value_24)
                                _stmt_stack[-1].append(value_25)
                                value_26 = _Cell(value_25)
                                _stmt_stack[-1].append(value_26)
                                value_27 = _Cell("name")
                                _stmt_stack[-1].append(value_27)
                                value_28 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_26, value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell(value_28)
                                _stmt_stack[-1].append(value_29)
                                value_30 = "AsyncFunction"
                                value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell(value_31)
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_29, value_32)
                                value_34 = value_33
                                value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_34,))
                                _stmt_stack[-1].append(value_35)
                                local_t2p_l2225_53e40170c7_35 = value_35
                                _roots.scopes[-1].append(local_t2p_l2225_53e40170c7_35)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_37 = local_t2p_l2225_53e40170c7_35
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_38)
                            if value_39:
                                value_41 = local_t2p_l2225_53e40170c7_35
                                value_40 = value_41
                            else:
                                value_42 = local_t2p_l2223_9cfcc964e7_3.get()
                                _stmt_stack[-1].append(value_42)
                                value_43 = _Cell(value_42)
                                _stmt_stack[-1].append(value_43)
                                value_44 = _Cell("Symbol")
                                _stmt_stack[-1].append(value_44)
                                value_45 = _Cell(True)
                                _stmt_stack[-1].append(value_45)
                                value_46 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_44, value_45)
                                _stmt_stack[-1].append(value_46)
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = _Cell("toStringTag")
                                _stmt_stack[-1].append(value_48)
                                value_49 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_47, value_48)
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_43, value_50)
                                _stmt_stack[-1].append(value_51)
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = "AsyncFunction"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_52, value_55)
                                value_57 = value_56
                                value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_57,))
                                _stmt_stack[-1].append(value_58)
                                value_40 = value_58
                            value_59 = _roots.keep(value_40)
                        value_21 = value_59
                    else:
                        value_60 = local_t2p_l2224_9f4ab76236_16
                        value_21 = value_60
                    value_61 = _roots.keep(value_21)
                _roots.operands[0].append(value_61)
                return value_61
            except (_Return, _Thrown) as _stmt_error:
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
                value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_62)
                return value_62
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f = False
def fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f(state, local_t2p_l2360_42eff40e7e_0, local_t2p_l2361_adc6937367_1, local_t2p_l2362_8e80d3f276_2, local_t2p_l2363_50fd08e87d_3, local_t2p_l2364_b0aa43fb22_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_a28d0c353178, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e58e5db16f = True
    with state._heap.frame(state, (local_t2p_l2360_42eff40e7e_0, local_t2p_l2361_adc6937367_1, local_t2p_l2362_8e80d3f276_2, local_t2p_l2363_50fd08e87d_3, local_t2p_l2364_b0aa43fb22_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2363_50fd08e87d_3.get()
                        local_t2p_l2365_28709fb8c6_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2365_28709fb8c6_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_8 = local_t2p_l2365_28709fb8c6_6
                    value_9 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_9)
                    value_10 = _storage._equal_e18b50ad06c684(value_8, value_9)
                    if value_10:
                        value_12 = "z.compile does not support async refinements, transforms, or checks"
                        value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                        _stmt_stack[-1].append(value_13)
                        value_11 = value_13
                    else:
                        value_14 = local_t2p_l2365_28709fb8c6_6
                        value_11 = value_14
                    value_15 = _roots.keep(value_11)
                local_t2p_l2366_fa80a698da_15 = value_15
                _roots.scopes[-1].append(local_t2p_l2366_fa80a698da_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = local_t2p_l2362_8e80d3f276_2.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2361_adc6937367_1.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                with _roots.heap.scope_context:
                    try:
                        value_21 = local_t2p_l2366_fa80a698da_15
                        value_22 = _Cell(value_21)
                        value_23 = _Vector([value_22], 1)
                        local_t2p_l2367_4ccd34bbf2_23 = _roots.bind(_Cell(value_23))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = _roots.keep(local_t2p_l2367_4ccd34bbf2_23)
                    value_26 = value_25
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = local_t2p_l2360_42eff40e7e_0.get()
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = _Cell(value_30)
                _stmt_stack[-1].append(value_31)
                value_32 = local_t2p_l2364_b0aa43fb22_4.get()
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, value_18, value_20, value_27, value_31, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l2361_adc6937367_1.value = value_34
            except (_Return, _Thrown) as _stmt_error:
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
                        value_35 = local_t2p_l2361_adc6937367_1.get()
                        local_t2p_l2368_391cf6e2d5_35 = value_35
                        _roots.scopes[-1].append(local_t2p_l2368_391cf6e2d5_35)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_37 = "name"
                        value_38 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_37,))
                        local_t2p_l2369_25b630f2fa_38 = value_38
                        _roots.scopes[-1].append(local_t2p_l2369_25b630f2fa_38)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_40 = "ZodCompileAsyncError"
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                            local_t2p_l2370_461196f39a_41 = value_41
                            _roots.scopes[-1].append(local_t2p_l2370_461196f39a_41)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_43 = local_t2p_l2368_391cf6e2d5_35
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l2369_25b630f2fa_38
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l2370_461196f39a_41
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = _Cell(True)
                            _stmt_stack[-1].append(value_49)
                            value_50 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_44, value_46, value_48, value_49)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_51 = local_t2p_l2370_461196f39a_41
                        value_52 = value_51
                    value_53 = _roots.keep(value_52)
            except (_Return, _Thrown) as _stmt_error:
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
                value_54 = local_t2p_l2361_adc6937367_1.get()
                _roots.operands[0].append(value_54)
                return value_54
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd = False
def fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd(state, local_t2p_l2480_39ca7350e3_0, local_t2p_l2481_fb58b9ced0_1, local_t2p_l2482_0eba94ae0f_2, local_t2p_l2483_0218ec63cd_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_ed1db57fcd = True
    with state._heap.frame(state, (local_t2p_l2480_39ca7350e3_0, local_t2p_l2481_fb58b9ced0_1, local_t2p_l2482_0eba94ae0f_2, local_t2p_l2483_0218ec63cd_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2481_fb58b9ced0_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2483_0218ec63cd_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2480_39ca7350e3_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2483_0218ec63cd_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2483_0218ec63cd_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c = False
def fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c(state, local_t2p_l2608_4d9e846211_0, local_t2p_l2609_de61bbf02c_1, local_t2p_l2610_fca7191765_2, local_t2p_l2611_006dd8deff_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c, unit_c5fed1039dd5, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c = True
    with state._heap.frame(state, (local_t2p_l2608_4d9e846211_0, local_t2p_l2609_de61bbf02c_1, local_t2p_l2610_fca7191765_2, local_t2p_l2611_006dd8deff_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2609_de61bbf02c_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2611_006dd8deff_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2608_4d9e846211_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2611_006dd8deff_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2611_006dd8deff_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2611_006dd8deff_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2611_006dd8deff_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_39d50c8421(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec = False
def fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec(state, local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1, local_t2p_l2658_93bafbe743_2, local_t2p_l2659_61be9619bc_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec, unit_00ad6fb9aff2, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec = True
    with state._heap.frame(state, (local_t2p_l2656_ad7650555a_0, local_t2p_l2657_81f0b54e1b_1, local_t2p_l2658_93bafbe743_2, local_t2p_l2659_61be9619bc_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2657_81f0b54e1b_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2659_61be9619bc_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2656_ad7650555a_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2659_61be9619bc_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2659_61be9619bc_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2659_61be9619bc_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2659_61be9619bc_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_a29c99242e(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79 = False
def fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79(state, local_t2p_l2700_963f2ce52c_0, local_t2p_l2701_0416e5801a_1, local_t2p_l2702_74a5f46753_2, local_t2p_l2703_35e1611b86_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79 = True
    with state._heap.frame(state, (local_t2p_l2700_963f2ce52c_0, local_t2p_l2701_0416e5801a_1, local_t2p_l2702_74a5f46753_2, local_t2p_l2703_35e1611b86_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2701_0416e5801a_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2703_35e1611b86_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2700_963f2ce52c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2703_35e1611b86_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2703_35e1611b86_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2703_35e1611b86_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6(state, value_6, value_8, value_10, value_15, value_20, value_25)
                _stmt_stack[-1].append(value_26)
                _roots.operands[0].append(value_26)
                return value_26
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac = False
def fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac(state, local_t2p_l2730_ab07790db6_0, local_t2p_l2731_31cfe86c7f_1, local_t2p_l2732_79cec42f0e_2, local_t2p_l2733_78d7a10d67_3, local_t2p_l2734_635ad4ada6_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_52c47f00ac = True
    with state._heap.frame(state, (local_t2p_l2730_ab07790db6_0, local_t2p_l2731_31cfe86c7f_1, local_t2p_l2732_79cec42f0e_2, local_t2p_l2733_78d7a10d67_3, local_t2p_l2734_635ad4ada6_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2730_ab07790db6_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2734_635ad4ada6_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2731_31cfe86c7f_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2732_79cec42f0e_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2734_635ad4ada6_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1d9697f3c8(state, value_7, value_9, value_11, value_13, value_18)
                _stmt_stack[-1].append(value_19)
                _roots.operands[0].append(value_19)
                return value_19
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914 = False
def fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914(state, local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1, local_t2p_l2868_b317765c19_2, local_t2p_l2869_ddd0305f97_3, local_t2p_l2870_2aee5315ee_4, local_t2p_l2871_691a6d4acb_5, local_t2p_l2872_70ca752c9f_6, local_t2p_l2873_c16f6eaadb_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_86ecf76914 = True
    with state._heap.frame(state, (local_t2p_l2866_fc3f3a72d8_0, local_t2p_l2867_8f9bdcf0d5_1, local_t2p_l2868_b317765c19_2, local_t2p_l2869_ddd0305f97_3, local_t2p_l2870_2aee5315ee_4, local_t2p_l2871_691a6d4acb_5, local_t2p_l2872_70ca752c9f_6, local_t2p_l2873_c16f6eaadb_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l2866_fc3f3a72d8_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2867_8f9bdcf0d5_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2868_b317765c19_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2869_ddd0305f97_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2873_c16f6eaadb_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l2870_2aee5315ee_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2871_691a6d4acb_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l2873_c16f6eaadb_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b = False
def fn____npm_cache_packages_e149b34141797f1bdf_e43607672b(state, local_t2p_l2959_8b3942af24_0, local_t2p_l2960_92b5eae8dd_1, local_t2p_l2961_d12fe6e4bb_2, local_t2p_l2962_c6d30f3e06_3, local_t2p_l2963_2048be8036_4, local_t2p_l2964_14861fe307_5, local_t2p_l2965_732eec0d1f_6, local_t2p_l2966_87a1a1fcc1_7, local_t2p_l2967_7e3f89cce7_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e43607672b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b, unit_4d89f1d7a209, unit_67ea2f6cc884, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e43607672b = True
    with state._heap.frame(state, (local_t2p_l2959_8b3942af24_0, local_t2p_l2960_92b5eae8dd_1, local_t2p_l2961_d12fe6e4bb_2, local_t2p_l2962_c6d30f3e06_3, local_t2p_l2963_2048be8036_4, local_t2p_l2964_14861fe307_5, local_t2p_l2965_732eec0d1f_6, local_t2p_l2966_87a1a1fcc1_7, local_t2p_l2967_7e3f89cce7_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l2967_7e3f89cce7_8.get()
                        local_t2p_l2968_14d9bf9c0d_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l2968_14d9bf9c0d_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l2968_14d9bf9c0d_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "write"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l2969_b7268b6272_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l2969_b7268b6272_17)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l2968_14d9bf9c0d_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l2969_b7268b6272_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l2970_da61af7284_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l2970_da61af7284_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l2970_da61af7284_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l2968_14d9bf9c0d_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l2969_b7268b6272_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = "const "
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l2963_2048be8036_4.get()
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = " = (() => {"
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_39, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = _roots.keep(_Vector([value_46], 1))
                            local_t2p_l2971_c8a9e9d2c3_47 = _roots.bind(_Cell(value_47))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_49 = _roots.keep(local_t2p_l2971_c8a9e9d2c3_47)
                        value_50 = value_49
                    value_51 = _Cell(value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_51)
                    _stmt_stack[-1].append(value_52)
                    value_53 = value_52
            except (_Return, _Thrown) as _stmt_error:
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
                        value_54 = local_t2p_l2967_7e3f89cce7_8.get()
                        local_t2p_l2972_0f3ca9c1b4_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l2972_0f3ca9c1b4_54)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_56 = local_t2p_l2972_0f3ca9c1b4_54
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = "indented"
                        value_59 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_58,))
                        _stmt_stack[-1].append(value_59)
                        value_60 = _Cell(value_59)
                        _stmt_stack[-1].append(value_60)
                        value_61 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_57, value_60)
                        _stmt_stack[-1].append(value_61)
                        local_t2p_l2973_800e7dcfd4_61 = value_61
                        _roots.scopes[-1].append(local_t2p_l2973_800e7dcfd4_61)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_63 = local_t2p_l2972_0f3ca9c1b4_54
                        value_64 = _Cell(value_63)
                        _stmt_stack[-1].append(value_64)
                        value_65 = local_t2p_l2973_800e7dcfd4_61
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_64, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l2974_b2c5e57c59_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l2974_b2c5e57c59_67)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_69 = local_t2p_l2974_b2c5e57c59_67
                    value_70 = _Cell(value_69)
                    _stmt_stack[-1].append(value_70)
                    value_71 = local_t2p_l2972_0f3ca9c1b4_54
                    value_72 = _Cell(value_71)
                    _stmt_stack[-1].append(value_72)
                    value_73 = local_t2p_l2973_800e7dcfd4_61
                    value_74 = _Cell(value_73)
                    _stmt_stack[-1].append(value_74)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_75 = _Cell("")
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(1.0)
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell("(d2) => {\n                const innerOutput = generateCheck(d2, ctx, def.innerType, accessor);\n                d2.write(`return ${innerOutput};`);\n            }")
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(False)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(True)
                            _stmt_stack[-1].append(value_79)
                            value_80 = local_t2p_l2959_8b3942af24_0.get()
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l2960_92b5eae8dd_1.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = local_t2p_l2961_d12fe6e4bb_2.get()
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            def value_86(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_87 = capture0.get()
                                    value_88 = _storage._copy_e18b50ad06c684(value_87, True)
                                    value_89 = _Cell(value_88)
                                    value_90 = capture1.get()
                                    value_91 = _storage._copy_e18b50ad06c684(value_90, True)
                                    value_92 = _Cell(value_91)
                                    value_93 = capture2.get()
                                    value_94 = _Cell(value_93)
                                    return value_86(value_89, value_92, value_94)
                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_274375d431), (state, capture0, capture1, capture2,))
                            value_95 = _roots.keep(value_86(value_81, value_83, value_85))
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_75, value_76, value_77, value_78, value_79, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = _roots.keep(_Vector([value_98], 1))
                            local_t2p_l2975_9375acc5e4_99 = _roots.bind(_Cell(value_99))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_101 = _roots.keep(local_t2p_l2975_9375acc5e4_99)
                        value_102 = value_101
                    value_103 = _Cell(value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_70, value_72, value_74, value_103)
                    _stmt_stack[-1].append(value_104)
                    value_105 = value_104
            except (_Return, _Thrown) as _stmt_error:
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
                        value_106 = local_t2p_l2967_7e3f89cce7_8.get()
                        local_t2p_l2976_bea3835ac1_106 = value_106
                        _roots.scopes[-1].append(local_t2p_l2976_bea3835ac1_106)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_108 = local_t2p_l2976_bea3835ac1_106
                        value_109 = _Cell(value_108)
                        _stmt_stack[-1].append(value_109)
                        value_110 = "write"
                        value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_109, value_112)
                        _stmt_stack[-1].append(value_113)
                        local_t2p_l2977_4caf908b11_113 = value_113
                        _roots.scopes[-1].append(local_t2p_l2977_4caf908b11_113)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_115 = local_t2p_l2976_bea3835ac1_106
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = local_t2p_l2977_4caf908b11_113
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_116, value_118)
                        _stmt_stack[-1].append(value_119)
                        local_t2p_l2978_0c2ec2ebfe_119 = value_119
                        _roots.scopes[-1].append(local_t2p_l2978_0c2ec2ebfe_119)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = local_t2p_l2978_0c2ec2ebfe_119
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l2976_bea3835ac1_106
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    value_125 = local_t2p_l2977_4caf908b11_113
                    value_126 = _Cell(value_125)
                    _stmt_stack[-1].append(value_126)
                    with _roots.heap.scope_context:
                        try:
                            value_127 = "})();"
                            value_128 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_127,))
                            value_129 = _Cell(value_128)
                            value_130 = _Vector([value_129], 1)
                            local_t2p_l2979_e598ed5474_130 = _roots.bind(_Cell(value_130))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_132 = _roots.keep(local_t2p_l2979_e598ed5474_130)
                        value_133 = value_132
                    value_134 = _Cell(value_133)
                    _stmt_stack[-1].append(value_134)
                    value_135 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_122, value_124, value_126, value_134)
                    _stmt_stack[-1].append(value_135)
                    value_136 = value_135
            except (_Return, _Thrown) as _stmt_error:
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
                        value_137 = local_t2p_l2967_7e3f89cce7_8.get()
                        local_t2p_l2980_0caf4e797e_137 = value_137
                        _roots.scopes[-1].append(local_t2p_l2980_0caf4e797e_137)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_139 = local_t2p_l2980_0caf4e797e_137
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = "write"
                        value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                        _stmt_stack[-1].append(value_142)
                        value_143 = _Cell(value_142)
                        _stmt_stack[-1].append(value_143)
                        value_144 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_140, value_143)
                        _stmt_stack[-1].append(value_144)
                        local_t2p_l2981_b24843ea65_144 = value_144
                        _roots.scopes[-1].append(local_t2p_l2981_b24843ea65_144)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_146 = local_t2p_l2980_0caf4e797e_137
                        value_147 = _Cell(value_146)
                        _stmt_stack[-1].append(value_147)
                        value_148 = local_t2p_l2981_b24843ea65_144
                        value_149 = _Cell(value_148)
                        _stmt_stack[-1].append(value_149)
                        value_150 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_147, value_149)
                        _stmt_stack[-1].append(value_150)
                        local_t2p_l2982_bd5ce9c8b0_150 = value_150
                        _roots.scopes[-1].append(local_t2p_l2982_bd5ce9c8b0_150)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_152 = local_t2p_l2982_bd5ce9c8b0_150
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = local_t2p_l2980_0caf4e797e_137
                    value_155 = _Cell(value_154)
                    _stmt_stack[-1].append(value_155)
                    value_156 = local_t2p_l2981_b24843ea65_144
                    value_157 = _Cell(value_156)
                    _stmt_stack[-1].append(value_157)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_158 = "if ("
                            value_159 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_158,))
                            _stmt_stack[-1].append(value_159)
                            value_160 = _Cell(value_159)
                            _stmt_stack[-1].append(value_160)
                            value_161 = local_t2p_l2963_2048be8036_4.get()
                            _stmt_stack[-1].append(value_161)
                            value_162 = _Cell(value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = _Cell(value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = " !== INVALID) "
                            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                            _stmt_stack[-1].append(value_168)
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            value_170 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_166, value_169)
                            _stmt_stack[-1].append(value_170)
                            value_171 = _Cell(value_170)
                            _stmt_stack[-1].append(value_171)
                            value_172 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_160, value_171)
                            _stmt_stack[-1].append(value_172)
                            value_173 = _Cell(value_172)
                            _stmt_stack[-1].append(value_173)
                            value_174 = local_t2p_l2962_c6d30f3e06_3.get()
                            _stmt_stack[-1].append(value_174)
                            value_175 = _Cell(value_174)
                            _stmt_stack[-1].append(value_175)
                            value_176 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = _Cell(value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_177)
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = " = "
                            value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_180,))
                            _stmt_stack[-1].append(value_181)
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_179, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l2963_2048be8036_4.get()
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_186)
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = ";"
                            value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                            _stmt_stack[-1].append(value_192)
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_190, value_193)
                            _stmt_stack[-1].append(value_194)
                            value_195 = _Cell(value_194)
                            _stmt_stack[-1].append(value_195)
                            value_196 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_184, value_195)
                            _stmt_stack[-1].append(value_196)
                            value_197 = _Cell(value_196)
                            _stmt_stack[-1].append(value_197)
                            value_198 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_173, value_197)
                            _stmt_stack[-1].append(value_198)
                            value_199 = _Cell(value_198)
                            _stmt_stack[-1].append(value_199)
                            value_200 = _roots.keep(_Vector([value_199], 1))
                            local_t2p_l2983_3faeab1e86_200 = _roots.bind(_Cell(value_200))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_202 = _roots.keep(local_t2p_l2983_3faeab1e86_200)
                        value_203 = value_202
                    value_204 = _Cell(value_203)
                    _stmt_stack[-1].append(value_204)
                    value_205 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_153, value_155, value_157, value_204)
                    _stmt_stack[-1].append(value_205)
                    value_206 = value_205
            except (_Return, _Thrown) as _stmt_error:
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
                value_207 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_207)
                return value_207
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0(state, local_t2p_l3239_84e9b8a2b7_0, local_t2p_l3240_5ba4a7421c_1, local_t2p_l3241_7e66dcc557_2, local_t2p_l3242_1bd6788164_3, local_t2p_l3243_a3f2d213e8_4, local_t2p_l3244_26532435f3_5, local_t2p_l3245_dbf40dde5a_6, local_t2p_l3246_930081bc08_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0, unit_00ad6fb9aff2, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b33c606c9e38, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0 = True
    with state._heap.frame(state, (local_t2p_l3239_84e9b8a2b7_0, local_t2p_l3240_5ba4a7421c_1, local_t2p_l3241_7e66dcc557_2, local_t2p_l3242_1bd6788164_3, local_t2p_l3243_a3f2d213e8_4, local_t2p_l3244_26532435f3_5, local_t2p_l3245_dbf40dde5a_6, local_t2p_l3246_930081bc08_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("elemVar")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l3247_7657c92deb_11 = value_11
                _roots.scopes[-1].append(local_t2p_l3247_7657c92deb_11)
            except (_Return, _Thrown) as _stmt_error:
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
                value_13 = _Cell("branchVar")
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(False)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_13, value_14)
                _stmt_stack[-1].append(value_15)
                local_t2p_l3248_bc24b03d78_15 = value_15
                _roots.scopes[-1].append(local_t2p_l3248_bc24b03d78_15)
            except (_Return, _Thrown) as _stmt_error:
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
                value_17 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:54858")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("dropsWhenAbsent")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(1.0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("function dropsWhenAbsent(schema) {\n    return schema._zod.optin === \"optional\" && schema._zod.optout === \"optional\";\n}")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_1252c9f3d7), (state, ))
                value_24 = _roots.keep(value_23())
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_17, value_18, value_19, value_20, value_21, value_22, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l3242_1bd6788164_3.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = _roots.keep(_Vector([value_33], 1))
                        local_t2p_l3249_def8bdce5f_34 = _roots.bind(_Cell(value_34))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_36 = _roots.keep(local_t2p_l3249_def8bdce5f_34)
                    value_37 = value_36
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("dropsWhenAbsent")
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(True)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_38, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_42)
                if value_43:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_44 = local_t2p_l3246_930081bc08_7.get()
                                local_t2p_l3250_07b3ddc1e1_44 = value_44
                                _roots.scopes[-1].append(local_t2p_l3250_07b3ddc1e1_44)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_46 = local_t2p_l3250_07b3ddc1e1_44
                                value_47 = _Cell(value_46)
                                _stmt_stack[-1].append(value_47)
                                value_48 = "write"
                                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_48,))
                                _stmt_stack[-1].append(value_49)
                                value_50 = _Cell(value_49)
                                _stmt_stack[-1].append(value_50)
                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_47, value_50)
                                _stmt_stack[-1].append(value_51)
                                local_t2p_l3251_10fe7ea290_51 = value_51
                                _roots.scopes[-1].append(local_t2p_l3251_10fe7ea290_51)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_53 = local_t2p_l3250_07b3ddc1e1_44
                                value_54 = _Cell(value_53)
                                _stmt_stack[-1].append(value_54)
                                value_55 = local_t2p_l3251_10fe7ea290_51
                                value_56 = _Cell(value_55)
                                _stmt_stack[-1].append(value_56)
                                value_57 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_54, value_56)
                                _stmt_stack[-1].append(value_57)
                                local_t2p_l3252_199b5cb9bc_57 = value_57
                                _roots.scopes[-1].append(local_t2p_l3252_199b5cb9bc_57)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_59 = local_t2p_l3252_199b5cb9bc_57
                            value_60 = _Cell(value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = local_t2p_l3250_07b3ddc1e1_44
                            value_62 = _Cell(value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = local_t2p_l3251_10fe7ea290_51
                            value_64 = _Cell(value_63)
                            _stmt_stack[-1].append(value_64)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_65 = ""
                                    value_66 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_65,))
                                    _stmt_stack[-1].append(value_66)
                                    value_67 = _Cell(value_66)
                                    _stmt_stack[-1].append(value_67)
                                    value_68 = local_t2p_l3240_5ba4a7421c_1.get()
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = _Cell(value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_69)
                                    _stmt_stack[-1].append(value_70)
                                    value_71 = _Cell(value_70)
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = _Cell(value_72)
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_67, value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = _Cell(value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = ".length = "
                                    value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = local_t2p_l3241_7e66dcc557_2.get()
                                    _stmt_stack[-1].append(value_79)
                                    value_80 = _Cell(value_79)
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = _Cell(value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = _Cell(value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = ";"
                                    value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                                    _stmt_stack[-1].append(value_86)
                                    value_87 = _Cell(value_86)
                                    _stmt_stack[-1].append(value_87)
                                    value_88 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_84, value_87)
                                    _stmt_stack[-1].append(value_88)
                                    value_89 = _Cell(value_88)
                                    _stmt_stack[-1].append(value_89)
                                    value_90 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_89)
                                    _stmt_stack[-1].append(value_90)
                                    value_91 = _Cell(value_90)
                                    _stmt_stack[-1].append(value_91)
                                    value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_75, value_91)
                                    _stmt_stack[-1].append(value_92)
                                    value_93 = _Cell(value_92)
                                    _stmt_stack[-1].append(value_93)
                                    value_94 = _roots.keep(_Vector([value_93], 1))
                                    local_t2p_l3253_937408518c_94 = _roots.bind(_Cell(value_94))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_96 = _roots.keep(local_t2p_l3253_937408518c_94)
                                value_97 = value_96
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_60, value_62, value_64, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = value_99
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _roots.operands[0].append(value_101)
                        return value_101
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
                value_102 = local_t2p_l3247_7657c92deb_11
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell("newVar")
                _stmt_stack[-1].append(value_105)
                value_106 = _Cell(1.0)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell(True)
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(True)
                _stmt_stack[-1].append(value_109)
                def value_110():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_110()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_111 = _roots.keep(value_110())
                value_112 = _Cell(value_111)
                _stmt_stack[-1].append(value_112)
                value_113 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_104, value_105, value_106, value_107, value_108, value_109, value_112)
                _stmt_stack[-1].append(value_113)
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(value_115)
                _stmt_stack[-1].append(value_116)
                with _roots.heap.scope_context:
                    try:
                        value_117 = local_t2p_l3239_84e9b8a2b7_0.get()
                        value_118 = _Cell(value_117)
                        value_119 = _Vector([value_118], 1)
                        local_t2p_l3254_959eb5e5ea_119 = _roots.bind(_Cell(value_119))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_121 = _roots.keep(local_t2p_l3254_959eb5e5ea_119)
                    value_122 = value_121
                value_123 = _Cell(value_122)
                _stmt_stack[-1].append(value_123)
                value_124 = _Cell("newVar")
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell(True)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_114, value_116, value_123, value_124, value_125)
                _stmt_stack[-1].append(value_126)
                value_127 = _Cell(value_126)
                _stmt_stack[-1].append(value_127)
                value_128 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_103, value_127)
            except (_Return, _Thrown) as _stmt_error:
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
                value_129 = local_t2p_l3248_bc24b03d78_15
                value_130 = _Cell(value_129)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("newVar")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(1.0)
                _stmt_stack[-1].append(value_133)
                value_134 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(True)
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(True)
                _stmt_stack[-1].append(value_136)
                def value_137():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_137()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_138 = _roots.keep(value_137())
                value_139 = _Cell(value_138)
                _stmt_stack[-1].append(value_139)
                value_140 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_131, value_132, value_133, value_134, value_135, value_136, value_139)
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(value_140)
                _stmt_stack[-1].append(value_141)
                value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(value_142)
                _stmt_stack[-1].append(value_143)
                with _roots.heap.scope_context:
                    try:
                        value_144 = local_t2p_l3239_84e9b8a2b7_0.get()
                        value_145 = _Cell(value_144)
                        value_146 = _Vector([value_145], 1)
                        local_t2p_l3255_b5ae313434_146 = _roots.bind(_Cell(value_146))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_148 = _roots.keep(local_t2p_l3255_b5ae313434_146)
                    value_149 = value_148
                value_150 = _Cell(value_149)
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell("newVar")
                _stmt_stack[-1].append(value_151)
                value_152 = _Cell(True)
                _stmt_stack[-1].append(value_152)
                value_153 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_141, value_143, value_150, value_151, value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = _Cell(value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_130, value_154)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_156 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3256_7af833cd4c_156 = value_156
                        _roots.scopes[-1].append(local_t2p_l3256_7af833cd4c_156)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_158 = local_t2p_l3256_7af833cd4c_156
                        value_159 = _Cell(value_158)
                        _stmt_stack[-1].append(value_159)
                        value_160 = "write"
                        value_161 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_160,))
                        _stmt_stack[-1].append(value_161)
                        value_162 = _Cell(value_161)
                        _stmt_stack[-1].append(value_162)
                        value_163 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_159, value_162)
                        _stmt_stack[-1].append(value_163)
                        local_t2p_l3257_9ebeba6641_163 = value_163
                        _roots.scopes[-1].append(local_t2p_l3257_9ebeba6641_163)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_165 = local_t2p_l3256_7af833cd4c_156
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = local_t2p_l3257_9ebeba6641_163
                        value_168 = _Cell(value_167)
                        _stmt_stack[-1].append(value_168)
                        value_169 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_166, value_168)
                        _stmt_stack[-1].append(value_169)
                        local_t2p_l3258_b260416300_169 = value_169
                        _roots.scopes[-1].append(local_t2p_l3258_b260416300_169)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_171 = local_t2p_l3258_b260416300_169
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = local_t2p_l3256_7af833cd4c_156
                    value_174 = _Cell(value_173)
                    _stmt_stack[-1].append(value_174)
                    value_175 = local_t2p_l3257_9ebeba6641_163
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_177 = "const "
                            value_178 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_177,))
                            _stmt_stack[-1].append(value_178)
                            value_179 = _Cell(value_178)
                            _stmt_stack[-1].append(value_179)
                            value_180 = local_t2p_l3247_7657c92deb_11
                            value_181 = _Cell(value_180)
                            _stmt_stack[-1].append(value_181)
                            value_182 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = _Cell(value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = " = undefined;"
                            value_187 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_186,))
                            _stmt_stack[-1].append(value_187)
                            value_188 = _Cell(value_187)
                            _stmt_stack[-1].append(value_188)
                            value_189 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_185, value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_179, value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = _roots.keep(_Vector([value_192], 1))
                            local_t2p_l3259_144c9f9242_193 = _roots.bind(_Cell(value_193))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_195 = _roots.keep(local_t2p_l3259_144c9f9242_193)
                        value_196 = value_195
                    value_197 = _Cell(value_196)
                    _stmt_stack[-1].append(value_197)
                    value_198 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_172, value_174, value_176, value_197)
                    _stmt_stack[-1].append(value_198)
                    value_199 = value_198
            except (_Return, _Thrown) as _stmt_error:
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
                        value_200 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3260_453502d88b_200 = value_200
                        _roots.scopes[-1].append(local_t2p_l3260_453502d88b_200)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_202 = local_t2p_l3260_453502d88b_200
                        value_203 = _Cell(value_202)
                        _stmt_stack[-1].append(value_203)
                        value_204 = "write"
                        value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell(value_205)
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_203, value_206)
                        _stmt_stack[-1].append(value_207)
                        local_t2p_l3261_f34926ec41_207 = value_207
                        _roots.scopes[-1].append(local_t2p_l3261_f34926ec41_207)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_209 = local_t2p_l3260_453502d88b_200
                        value_210 = _Cell(value_209)
                        _stmt_stack[-1].append(value_210)
                        value_211 = local_t2p_l3261_f34926ec41_207
                        value_212 = _Cell(value_211)
                        _stmt_stack[-1].append(value_212)
                        value_213 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_210, value_212)
                        _stmt_stack[-1].append(value_213)
                        local_t2p_l3262_f0e64142cb_213 = value_213
                        _roots.scopes[-1].append(local_t2p_l3262_f0e64142cb_213)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_215 = local_t2p_l3262_f0e64142cb_213
                    value_216 = _Cell(value_215)
                    _stmt_stack[-1].append(value_216)
                    value_217 = local_t2p_l3260_453502d88b_200
                    value_218 = _Cell(value_217)
                    _stmt_stack[-1].append(value_218)
                    value_219 = local_t2p_l3261_f34926ec41_207
                    value_220 = _Cell(value_219)
                    _stmt_stack[-1].append(value_220)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_221 = "const "
                            value_222 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_221,))
                            _stmt_stack[-1].append(value_222)
                            value_223 = _Cell(value_222)
                            _stmt_stack[-1].append(value_223)
                            value_224 = local_t2p_l3248_bc24b03d78_15
                            value_225 = _Cell(value_224)
                            _stmt_stack[-1].append(value_225)
                            value_226 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = _Cell(value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_227)
                            _stmt_stack[-1].append(value_228)
                            value_229 = _Cell(value_228)
                            _stmt_stack[-1].append(value_229)
                            value_230 = " = (() => {"
                            value_231 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_230,))
                            _stmt_stack[-1].append(value_231)
                            value_232 = _Cell(value_231)
                            _stmt_stack[-1].append(value_232)
                            value_233 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_229, value_232)
                            _stmt_stack[-1].append(value_233)
                            value_234 = _Cell(value_233)
                            _stmt_stack[-1].append(value_234)
                            value_235 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_223, value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = _roots.keep(_Vector([value_236], 1))
                            local_t2p_l3263_280108fc7f_237 = _roots.bind(_Cell(value_237))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_239 = _roots.keep(local_t2p_l3263_280108fc7f_237)
                        value_240 = value_239
                    value_241 = _Cell(value_240)
                    _stmt_stack[-1].append(value_241)
                    value_242 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_216, value_218, value_220, value_241)
                    _stmt_stack[-1].append(value_242)
                    value_243 = value_242
            except (_Return, _Thrown) as _stmt_error:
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
                        value_244 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3264_8a226ad5bb_244 = value_244
                        _roots.scopes[-1].append(local_t2p_l3264_8a226ad5bb_244)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_246 = local_t2p_l3264_8a226ad5bb_244
                        value_247 = _Cell(value_246)
                        _stmt_stack[-1].append(value_247)
                        value_248 = "indented"
                        value_249 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_248,))
                        _stmt_stack[-1].append(value_249)
                        value_250 = _Cell(value_249)
                        _stmt_stack[-1].append(value_250)
                        value_251 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_247, value_250)
                        _stmt_stack[-1].append(value_251)
                        local_t2p_l3265_9f7e57829d_251 = value_251
                        _roots.scopes[-1].append(local_t2p_l3265_9f7e57829d_251)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_253 = local_t2p_l3264_8a226ad5bb_244
                        value_254 = _Cell(value_253)
                        _stmt_stack[-1].append(value_254)
                        value_255 = local_t2p_l3265_9f7e57829d_251
                        value_256 = _Cell(value_255)
                        _stmt_stack[-1].append(value_256)
                        value_257 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_254, value_256)
                        _stmt_stack[-1].append(value_257)
                        local_t2p_l3266_a268427019_257 = value_257
                        _roots.scopes[-1].append(local_t2p_l3266_a268427019_257)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_259 = local_t2p_l3266_a268427019_257
                    value_260 = _Cell(value_259)
                    _stmt_stack[-1].append(value_260)
                    value_261 = local_t2p_l3264_8a226ad5bb_244
                    value_262 = _Cell(value_261)
                    _stmt_stack[-1].append(value_262)
                    value_263 = local_t2p_l3265_9f7e57829d_251
                    value_264 = _Cell(value_263)
                    _stmt_stack[-1].append(value_264)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_265 = _Cell("")
                            _stmt_stack[-1].append(value_265)
                            value_266 = _Cell(1.0)
                            _stmt_stack[-1].append(value_266)
                            value_267 = _Cell("(d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    }")
                            _stmt_stack[-1].append(value_267)
                            value_268 = _Cell(False)
                            _stmt_stack[-1].append(value_268)
                            value_269 = _Cell(True)
                            _stmt_stack[-1].append(value_269)
                            value_270 = local_t2p_l3239_84e9b8a2b7_0.get()
                            _stmt_stack[-1].append(value_270)
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = local_t2p_l3242_1bd6788164_3.get()
                            _stmt_stack[-1].append(value_272)
                            value_273 = _Cell(value_272)
                            _stmt_stack[-1].append(value_273)
                            value_274 = local_t2p_l3247_7657c92deb_11
                            value_275 = _Cell(value_274)
                            _stmt_stack[-1].append(value_275)
                            def value_276(capture0, capture1, capture2):
                                def invoke(argument3, argument4, argument5, argument6):
                                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787(state, capture0, capture1, capture2, _Cell(argument3), _Cell(argument4), _Cell(argument5), _Cell(argument6))
                                def clone():
                                    value_277 = capture0.get()
                                    value_278 = _storage._copy_e18b50ad06c684(value_277, True)
                                    value_279 = _Cell(value_278)
                                    value_280 = capture1.get()
                                    value_281 = _Cell(value_280)
                                    value_282 = capture2.get()
                                    value_283 = _Cell(value_282)
                                    return value_276(value_279, value_281, value_283)
                                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_b3535aa787), (state, capture0, capture1, capture2,))
                            value_284 = _roots.keep(value_276(value_271, value_273, value_275))
                            value_285 = _Cell(value_284)
                            _stmt_stack[-1].append(value_285)
                            value_286 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_265, value_266, value_267, value_268, value_269, value_285)
                            _stmt_stack[-1].append(value_286)
                            value_287 = _Cell(value_286)
                            _stmt_stack[-1].append(value_287)
                            value_288 = _roots.keep(_Vector([value_287], 1))
                            local_t2p_l3267_09875f257f_288 = _roots.bind(_Cell(value_288))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_290 = _roots.keep(local_t2p_l3267_09875f257f_288)
                        value_291 = value_290
                    value_292 = _Cell(value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_260, value_262, value_264, value_292)
                    _stmt_stack[-1].append(value_293)
                    value_294 = value_293
            except (_Return, _Thrown) as _stmt_error:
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
                        value_295 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3268_acd627d0bb_295 = value_295
                        _roots.scopes[-1].append(local_t2p_l3268_acd627d0bb_295)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_297 = local_t2p_l3268_acd627d0bb_295
                        value_298 = _Cell(value_297)
                        _stmt_stack[-1].append(value_298)
                        value_299 = "write"
                        value_300 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_299,))
                        _stmt_stack[-1].append(value_300)
                        value_301 = _Cell(value_300)
                        _stmt_stack[-1].append(value_301)
                        value_302 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_298, value_301)
                        _stmt_stack[-1].append(value_302)
                        local_t2p_l3269_da3862c4f4_302 = value_302
                        _roots.scopes[-1].append(local_t2p_l3269_da3862c4f4_302)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_304 = local_t2p_l3268_acd627d0bb_295
                        value_305 = _Cell(value_304)
                        _stmt_stack[-1].append(value_305)
                        value_306 = local_t2p_l3269_da3862c4f4_302
                        value_307 = _Cell(value_306)
                        _stmt_stack[-1].append(value_307)
                        value_308 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_305, value_307)
                        _stmt_stack[-1].append(value_308)
                        local_t2p_l3270_edac18ac07_308 = value_308
                        _roots.scopes[-1].append(local_t2p_l3270_edac18ac07_308)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_310 = local_t2p_l3270_edac18ac07_308
                    value_311 = _Cell(value_310)
                    _stmt_stack[-1].append(value_311)
                    value_312 = local_t2p_l3268_acd627d0bb_295
                    value_313 = _Cell(value_312)
                    _stmt_stack[-1].append(value_313)
                    value_314 = local_t2p_l3269_da3862c4f4_302
                    value_315 = _Cell(value_314)
                    _stmt_stack[-1].append(value_315)
                    with _roots.heap.scope_context:
                        try:
                            value_316 = "})();"
                            value_317 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_316,))
                            value_318 = _Cell(value_317)
                            value_319 = _Vector([value_318], 1)
                            local_t2p_l3271_64631f0be1_319 = _roots.bind(_Cell(value_319))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_321 = _roots.keep(local_t2p_l3271_64631f0be1_319)
                        value_322 = value_321
                    value_323 = _Cell(value_322)
                    _stmt_stack[-1].append(value_323)
                    value_324 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_311, value_313, value_315, value_323)
                    _stmt_stack[-1].append(value_324)
                    value_325 = value_324
            except (_Return, _Thrown) as _stmt_error:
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
                        value_326 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3272_6e70aa32de_326 = value_326
                        _roots.scopes[-1].append(local_t2p_l3272_6e70aa32de_326)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_328 = local_t2p_l3272_6e70aa32de_326
                        value_329 = _Cell(value_328)
                        _stmt_stack[-1].append(value_329)
                        value_330 = "write"
                        value_331 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_330,))
                        _stmt_stack[-1].append(value_331)
                        value_332 = _Cell(value_331)
                        _stmt_stack[-1].append(value_332)
                        value_333 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_329, value_332)
                        _stmt_stack[-1].append(value_333)
                        local_t2p_l3273_93467d3db2_333 = value_333
                        _roots.scopes[-1].append(local_t2p_l3273_93467d3db2_333)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_335 = local_t2p_l3272_6e70aa32de_326
                        value_336 = _Cell(value_335)
                        _stmt_stack[-1].append(value_336)
                        value_337 = local_t2p_l3273_93467d3db2_333
                        value_338 = _Cell(value_337)
                        _stmt_stack[-1].append(value_338)
                        value_339 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_336, value_338)
                        _stmt_stack[-1].append(value_339)
                        local_t2p_l3274_746213927d_339 = value_339
                        _roots.scopes[-1].append(local_t2p_l3274_746213927d_339)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_341 = local_t2p_l3274_746213927d_339
                    value_342 = _Cell(value_341)
                    _stmt_stack[-1].append(value_342)
                    value_343 = local_t2p_l3272_6e70aa32de_326
                    value_344 = _Cell(value_343)
                    _stmt_stack[-1].append(value_344)
                    value_345 = local_t2p_l3273_93467d3db2_333
                    value_346 = _Cell(value_345)
                    _stmt_stack[-1].append(value_346)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_347 = "if ("
                            value_348 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_347,))
                            _stmt_stack[-1].append(value_348)
                            value_349 = _Cell(value_348)
                            _stmt_stack[-1].append(value_349)
                            value_350 = local_t2p_l3248_bc24b03d78_15
                            value_351 = _Cell(value_350)
                            _stmt_stack[-1].append(value_351)
                            value_352 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_351)
                            _stmt_stack[-1].append(value_352)
                            value_353 = _Cell(value_352)
                            _stmt_stack[-1].append(value_353)
                            value_354 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_353)
                            _stmt_stack[-1].append(value_354)
                            value_355 = _Cell(value_354)
                            _stmt_stack[-1].append(value_355)
                            value_356 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_349, value_355)
                            _stmt_stack[-1].append(value_356)
                            value_357 = _Cell(value_356)
                            _stmt_stack[-1].append(value_357)
                            value_358 = " === INVALID || "
                            value_359 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_358,))
                            _stmt_stack[-1].append(value_359)
                            value_360 = _Cell(value_359)
                            _stmt_stack[-1].append(value_360)
                            value_361 = local_t2p_l3248_bc24b03d78_15
                            value_362 = _Cell(value_361)
                            _stmt_stack[-1].append(value_362)
                            value_363 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = _Cell(value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = _Cell(value_365)
                            _stmt_stack[-1].append(value_366)
                            value_367 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_360, value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = _Cell(value_367)
                            _stmt_stack[-1].append(value_368)
                            value_369 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_357, value_368)
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = " === undefined) "
                            value_372 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_371,))
                            _stmt_stack[-1].append(value_372)
                            value_373 = _Cell(value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = local_t2p_l3240_5ba4a7421c_1.get()
                            _stmt_stack[-1].append(value_374)
                            value_375 = _Cell(value_374)
                            _stmt_stack[-1].append(value_375)
                            value_376 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_375)
                            _stmt_stack[-1].append(value_376)
                            value_377 = _Cell(value_376)
                            _stmt_stack[-1].append(value_377)
                            value_378 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_377)
                            _stmt_stack[-1].append(value_378)
                            value_379 = _Cell(value_378)
                            _stmt_stack[-1].append(value_379)
                            value_380 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_373, value_379)
                            _stmt_stack[-1].append(value_380)
                            value_381 = _Cell(value_380)
                            _stmt_stack[-1].append(value_381)
                            value_382 = ".length = "
                            value_383 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_382,))
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell(value_383)
                            _stmt_stack[-1].append(value_384)
                            value_385 = local_t2p_l3241_7e66dcc557_2.get()
                            _stmt_stack[-1].append(value_385)
                            value_386 = _Cell(value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_386)
                            _stmt_stack[-1].append(value_387)
                            value_388 = _Cell(value_387)
                            _stmt_stack[-1].append(value_388)
                            value_389 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_388)
                            _stmt_stack[-1].append(value_389)
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = ";"
                            value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                            _stmt_stack[-1].append(value_392)
                            value_393 = _Cell(value_392)
                            _stmt_stack[-1].append(value_393)
                            value_394 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_390, value_393)
                            _stmt_stack[-1].append(value_394)
                            value_395 = _Cell(value_394)
                            _stmt_stack[-1].append(value_395)
                            value_396 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_384, value_395)
                            _stmt_stack[-1].append(value_396)
                            value_397 = _Cell(value_396)
                            _stmt_stack[-1].append(value_397)
                            value_398 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_381, value_397)
                            _stmt_stack[-1].append(value_398)
                            value_399 = _Cell(value_398)
                            _stmt_stack[-1].append(value_399)
                            value_400 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_370, value_399)
                            _stmt_stack[-1].append(value_400)
                            value_401 = _Cell(value_400)
                            _stmt_stack[-1].append(value_401)
                            value_402 = _roots.keep(_Vector([value_401], 1))
                            local_t2p_l3275_c15127d773_402 = _roots.bind(_Cell(value_402))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_404 = _roots.keep(local_t2p_l3275_c15127d773_402)
                        value_405 = value_404
                    value_406 = _Cell(value_405)
                    _stmt_stack[-1].append(value_406)
                    value_407 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_342, value_344, value_346, value_406)
                    _stmt_stack[-1].append(value_407)
                    value_408 = value_407
            except (_Return, _Thrown) as _stmt_error:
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
                        value_409 = local_t2p_l3246_930081bc08_7.get()
                        local_t2p_l3276_4568ea5a5a_409 = value_409
                        _roots.scopes[-1].append(local_t2p_l3276_4568ea5a5a_409)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_411 = local_t2p_l3276_4568ea5a5a_409
                        value_412 = _Cell(value_411)
                        _stmt_stack[-1].append(value_412)
                        value_413 = "write"
                        value_414 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_413,))
                        _stmt_stack[-1].append(value_414)
                        value_415 = _Cell(value_414)
                        _stmt_stack[-1].append(value_415)
                        value_416 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_412, value_415)
                        _stmt_stack[-1].append(value_416)
                        local_t2p_l3277_bf08cdcc57_416 = value_416
                        _roots.scopes[-1].append(local_t2p_l3277_bf08cdcc57_416)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_418 = local_t2p_l3276_4568ea5a5a_409
                        value_419 = _Cell(value_418)
                        _stmt_stack[-1].append(value_419)
                        value_420 = local_t2p_l3277_bf08cdcc57_416
                        value_421 = _Cell(value_420)
                        _stmt_stack[-1].append(value_421)
                        value_422 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_419, value_421)
                        _stmt_stack[-1].append(value_422)
                        local_t2p_l3278_16953aae1f_422 = value_422
                        _roots.scopes[-1].append(local_t2p_l3278_16953aae1f_422)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_424 = local_t2p_l3278_16953aae1f_422
                    value_425 = _Cell(value_424)
                    _stmt_stack[-1].append(value_425)
                    value_426 = local_t2p_l3276_4568ea5a5a_409
                    value_427 = _Cell(value_426)
                    _stmt_stack[-1].append(value_427)
                    value_428 = local_t2p_l3277_bf08cdcc57_416
                    value_429 = _Cell(value_428)
                    _stmt_stack[-1].append(value_429)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_430 = "else "
                            value_431 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_430,))
                            _stmt_stack[-1].append(value_431)
                            value_432 = _Cell(value_431)
                            _stmt_stack[-1].append(value_432)
                            value_433 = local_t2p_l3240_5ba4a7421c_1.get()
                            _stmt_stack[-1].append(value_433)
                            value_434 = _Cell(value_433)
                            _stmt_stack[-1].append(value_434)
                            value_435 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_434)
                            _stmt_stack[-1].append(value_435)
                            value_436 = _Cell(value_435)
                            _stmt_stack[-1].append(value_436)
                            value_437 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_436)
                            _stmt_stack[-1].append(value_437)
                            value_438 = _Cell(value_437)
                            _stmt_stack[-1].append(value_438)
                            value_439 = "["
                            value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                            _stmt_stack[-1].append(value_440)
                            value_441 = _Cell(value_440)
                            _stmt_stack[-1].append(value_441)
                            value_442 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_438, value_441)
                            _stmt_stack[-1].append(value_442)
                            value_443 = _Cell(value_442)
                            _stmt_stack[-1].append(value_443)
                            value_444 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_432, value_443)
                            _stmt_stack[-1].append(value_444)
                            value_445 = _Cell(value_444)
                            _stmt_stack[-1].append(value_445)
                            value_446 = local_t2p_l3241_7e66dcc557_2.get()
                            _stmt_stack[-1].append(value_446)
                            value_447 = _Cell(value_446)
                            _stmt_stack[-1].append(value_447)
                            value_448 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_447)
                            _stmt_stack[-1].append(value_448)
                            value_449 = _Cell(value_448)
                            _stmt_stack[-1].append(value_449)
                            value_450 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_449)
                            _stmt_stack[-1].append(value_450)
                            value_451 = _Cell(value_450)
                            _stmt_stack[-1].append(value_451)
                            value_452 = "] = "
                            value_453 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_452,))
                            _stmt_stack[-1].append(value_453)
                            value_454 = _Cell(value_453)
                            _stmt_stack[-1].append(value_454)
                            value_455 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_451, value_454)
                            _stmt_stack[-1].append(value_455)
                            value_456 = _Cell(value_455)
                            _stmt_stack[-1].append(value_456)
                            value_457 = local_t2p_l3248_bc24b03d78_15
                            value_458 = _Cell(value_457)
                            _stmt_stack[-1].append(value_458)
                            value_459 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_458)
                            _stmt_stack[-1].append(value_459)
                            value_460 = _Cell(value_459)
                            _stmt_stack[-1].append(value_460)
                            value_461 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_460)
                            _stmt_stack[-1].append(value_461)
                            value_462 = _Cell(value_461)
                            _stmt_stack[-1].append(value_462)
                            value_463 = ";"
                            value_464 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_463,))
                            _stmt_stack[-1].append(value_464)
                            value_465 = _Cell(value_464)
                            _stmt_stack[-1].append(value_465)
                            value_466 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_462, value_465)
                            _stmt_stack[-1].append(value_466)
                            value_467 = _Cell(value_466)
                            _stmt_stack[-1].append(value_467)
                            value_468 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_456, value_467)
                            _stmt_stack[-1].append(value_468)
                            value_469 = _Cell(value_468)
                            _stmt_stack[-1].append(value_469)
                            value_470 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_445, value_469)
                            _stmt_stack[-1].append(value_470)
                            value_471 = _Cell(value_470)
                            _stmt_stack[-1].append(value_471)
                            value_472 = _roots.keep(_Vector([value_471], 1))
                            local_t2p_l3279_c11c739f4f_472 = _roots.bind(_Cell(value_472))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_474 = _roots.keep(local_t2p_l3279_c11c739f4f_472)
                        value_475 = value_474
                    value_476 = _Cell(value_475)
                    _stmt_stack[-1].append(value_476)
                    value_477 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_425, value_427, value_429, value_476)
                    _stmt_stack[-1].append(value_477)
                    value_478 = value_477
            except (_Return, _Thrown) as _stmt_error:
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
                value_479 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_479)
                return value_479
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf = False
def fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf(state, local_t2p_l3280_fcac4ce013_0, local_t2p_l3281_6ef702e8f3_1, local_t2p_l3282_35d285cc9b_2, local_t2p_l3283_e4e2975c1a_3, local_t2p_l3284_e369f983cb_4, local_t2p_l3285_c56f8236ee_5, local_t2p_l3286_ba44afa505_6, local_t2p_l3287_9701f60321_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_656c81a8bf = True
    with state._heap.frame(state, (local_t2p_l3280_fcac4ce013_0, local_t2p_l3281_6ef702e8f3_1, local_t2p_l3282_35d285cc9b_2, local_t2p_l3283_e4e2975c1a_3, local_t2p_l3284_e369f983cb_4, local_t2p_l3285_c56f8236ee_5, local_t2p_l3286_ba44afa505_6, local_t2p_l3287_9701f60321_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = local_t2p_l3280_fcac4ce013_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3281_6ef702e8f3_1.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l3282_35d285cc9b_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l3283_e4e2975c1a_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l3287_9701f60321_7.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l3284_e369f983cb_4.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3285_c56f8236ee_5.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = local_t2p_l3287_9701f60321_7.get()
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(0.0)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = fn____npm_cache_packages_e149b34141797f1bdf_506967c6a0(state, value_10, value_12, value_14, value_16, value_18, value_20, value_22, value_27)
                _stmt_stack[-1].append(value_28)
                _roots.operands[0].append(value_28)
                return value_28
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067 = False
def fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067(state, local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1, local_t2p_l3362_08d795fbff_2, local_t2p_l3363_e13e180e3d_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067, unit_232313f05355, unit_978244ecfe9e, unit_ac73ed8aef22, unit_d79bc5f7d0bd
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_5c1bebf067 = True
    with state._heap.frame(state, (local_t2p_l3360_c1c6c3d2ea_0, local_t2p_l3361_8882c635ea_1, local_t2p_l3362_08d795fbff_2, local_t2p_l3363_e13e180e3d_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_5 = local_t2p_l3363_e13e180e3d_3.get()
                        _stmt_stack[-1].append(value_5)
                        value_6 = _Cell(value_5)
                        _stmt_stack[-1].append(value_6)
                        value_7 = _Cell("_zod")
                        _stmt_stack[-1].append(value_7)
                        value_8 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_6, value_7)
                        _stmt_stack[-1].append(value_8)
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = _Cell("def")
                        _stmt_stack[-1].append(value_10)
                        value_11 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_9, value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = _Cell("type")
                        _stmt_stack[-1].append(value_13)
                        value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "literal"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_15, value_18)
                        value_20 = value_19
                        value_21 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_20,))
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l3364_5f23bf9acb_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l3364_5f23bf9acb_21)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_23 = local_t2p_l3364_5f23bf9acb_21
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_24)
                    if value_25:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_27 = local_t2p_l3363_e13e180e3d_3.get()
                                _stmt_stack[-1].append(value_27)
                                value_28 = _Cell(value_27)
                                _stmt_stack[-1].append(value_28)
                                value_29 = _Cell("_zod")
                                _stmt_stack[-1].append(value_29)
                                value_30 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_28, value_29)
                                _stmt_stack[-1].append(value_30)
                                value_31 = _Cell(value_30)
                                _stmt_stack[-1].append(value_31)
                                value_32 = _Cell("def")
                                _stmt_stack[-1].append(value_32)
                                value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                _stmt_stack[-1].append(value_33)
                                value_34 = _Cell(value_33)
                                _stmt_stack[-1].append(value_34)
                                value_35 = _Cell("checks")
                                _stmt_stack[-1].append(value_35)
                                value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                _stmt_stack[-1].append(value_36)
                                local_t2p_l3365_7063b1b2c3_36 = value_36
                                _roots.scopes[-1].append(local_t2p_l3365_7063b1b2c3_36)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_38 = local_t2p_l3365_7063b1b2c3_36
                            value_39 = value_38.tag
                            value_40 = value_39 == 0
                            value_41 = value_40
                            if not value_40:
                                value_42 = local_t2p_l3365_7063b1b2c3_36
                                value_43 = value_42.tag
                                value_44 = value_43 == 1
                                value_41 = value_44
                            if value_41:
                                value_46 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_46)
                                value_45 = value_46
                            else:
                                value_47 = local_t2p_l3365_7063b1b2c3_36
                                value_48 = _Cell(value_47)
                                _stmt_stack[-1].append(value_48)
                                value_49 = _Cell("length")
                                _stmt_stack[-1].append(value_49)
                                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                                _stmt_stack[-1].append(value_50)
                                value_45 = value_50
                            value_51 = _roots.keep(value_45)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_52)
                        value_54 = not (value_53)
                        value_55 = value_54
                        value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_55,))
                        _stmt_stack[-1].append(value_56)
                        value_26 = value_56
                    else:
                        value_57 = local_t2p_l3364_5f23bf9acb_21
                        value_26 = value_57
                    value_58 = _roots.keep(value_26)
                _roots.operands[0].append(value_58)
                return value_58
            except (_Return, _Thrown) as _stmt_error:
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
