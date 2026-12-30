# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24 = False
def fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24(state, local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l28_fa5f01525c_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24, unit_232313f05355, unit_27fa1200fdb8, unit_2fd2b32da27f, unit_4d89f1d7a209, unit_5f1acd6a945c, unit_7b3fe7ddb961, unit_8b34cb6ffd73, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d68edc6a040f, unit_d79bc5f7d0bd, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_npm_zod.units.v4.core import memoizer_1af7200af7 as unit_8b34cb6ffd73
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_75aea2ee24 = True
    with state._heap.frame(state, (local_t2p_l24_80c640f929_0, local_t2p_l25_e68f9c066f_1, local_t2p_l26_3953cfda15_2, local_t2p_l27_bbe1d21ecf_3, local_t2p_l28_fa5f01525c_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("clone")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l29_4c5d1997b2_8 = value_8
                _roots.scopes[-1].append(local_t2p_l29_4c5d1997b2_8)
            except (_Return, _Thrown) as _stmt_error:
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
                value_10 = _Cell("liveRun")
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(False)
                _stmt_stack[-1].append(value_11)
                value_12 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_10, value_11)
                _stmt_stack[-1].append(value_12)
                local_t2p_l30_f4b3324412_12 = value_12
                _roots.scopes[-1].append(local_t2p_l30_f4b3324412_12)
            except (_Return, _Thrown) as _stmt_error:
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
                value_14 = _Cell("originalRun")
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(False)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                local_t2p_l31_c45a39a612_16 = value_16
                _roots.scopes[-1].append(local_t2p_l31_c45a39a612_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = _Cell("wrapped")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(False)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                local_t2p_l32_adacdc6612_20 = value_20
                _roots.scopes[-1].append(local_t2p_l32_adacdc6612_20)
            except (_Return, _Thrown) as _stmt_error:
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
                value_22 = state.global____npm_cache_packages_e149b34141797f1bdf_3ee6bd47ec.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell("isRecursiveSchema")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell("isRecursiveSchema")
                _stmt_stack[-1].append(value_25)
                value_26 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleReadImp_0de124bd2a(state, value_23, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(value_28)
                _stmt_stack[-1].append(value_29)
                with _roots.heap.scope_context:
                    try:
                        value_30 = local_t2p_l27_bbe1d21ecf_3.get()
                        value_31 = _Cell(value_30)
                        value_32 = _Vector([value_31], 1)
                        local_t2p_l33_2273933e52_32 = _roots.bind(_Cell(value_32))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_34 = _roots.keep(local_t2p_l33_2273933e52_32)
                    value_35 = value_34
                value_36 = _Cell(value_35)
                _stmt_stack[-1].append(value_36)
                value_37 = _Cell("isRecursiveSchema")
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(True)
                _stmt_stack[-1].append(value_38)
                value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_40)
                if value_41:
                    _stmt_stack.append([])
                    try:
                        value_42 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_42)
                        value_43 = _Cell(value_42)
                        _stmt_stack[-1].append(value_43)
                        value_44 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_44)
                        value_45 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_43, value_44)
                        _stmt_stack[-1].append(value_45)
                        value_46 = _Cell(value_45)
                        _stmt_stack[-1].append(value_46)
                        with _roots.heap.scope_context:
                            try:
                                value_47 = "a schema whose subtree contains a reference cycle"
                                value_48 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_47,))
                                value_49 = _Cell(value_48)
                                value_50 = _Vector([value_49], 1)
                                local_t2p_l34_ff37ecc8ca_50 = _roots.bind(_Cell(value_50))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_52 = _roots.keep(local_t2p_l34_ff37ecc8ca_50)
                            value_53 = value_52
                        value_54 = _Cell(value_53)
                        _stmt_stack[-1].append(value_54)
                        value_55 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_46, value_54)
                        _stmt_stack[-1].append(value_55)
                        raise _Thrown("_exception_e18b50ad06c684", value_55, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_56 = local_t2p_l29_4c5d1997b2_8
                value_57 = _Cell(value_56)
                _stmt_stack[-1].append(value_57)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_58 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l35_b2aa569bbd_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l35_b2aa569bbd_60)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_62 = local_t2p_l35_b2aa569bbd_60
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = "clone"
                        value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_63, value_66)
                        _stmt_stack[-1].append(value_67)
                        local_t2p_l36_817f2a98e4_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l36_817f2a98e4_67)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_69 = local_t2p_l35_b2aa569bbd_60
                        value_70 = _Cell(value_69)
                        _stmt_stack[-1].append(value_70)
                        value_71 = local_t2p_l36_817f2a98e4_67
                        value_72 = _Cell(value_71)
                        _stmt_stack[-1].append(value_72)
                        value_73 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_70, value_72)
                        _stmt_stack[-1].append(value_73)
                        local_t2p_l37_91a9f6584d_73 = value_73
                        _roots.scopes[-1].append(local_t2p_l37_91a9f6584d_73)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_75 = local_t2p_l37_91a9f6584d_73
                    value_76 = _Cell(value_75)
                    _stmt_stack[-1].append(value_76)
                    value_77 = local_t2p_l35_b2aa569bbd_60
                    value_78 = _Cell(value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = local_t2p_l36_817f2a98e4_67
                    value_80 = _Cell(value_79)
                    _stmt_stack[-1].append(value_80)
                    with _roots.heap.scope_context:
                        try:
                            value_81 = local_t2p_l27_bbe1d21ecf_3.get()
                            value_82 = _Cell(value_81)
                            value_83 = _Vector([value_82], 1)
                            local_t2p_l38_1ba6fabe56_83 = _roots.bind(_Cell(value_83))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_85 = _roots.keep(local_t2p_l38_1ba6fabe56_83)
                        value_86 = value_85
                    value_87 = _Cell(value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_76, value_78, value_80, value_87)
                    _stmt_stack[-1].append(value_88)
                    value_89 = value_88
                value_90 = _Cell(value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_57, value_90)
            except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l30_f4b3324412_12
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                value_94 = local_t2p_l27_bbe1d21ecf_3.get()
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell(value_94)
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("_zod")
                _stmt_stack[-1].append(value_96)
                value_97 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_95, value_96)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell("run")
                _stmt_stack[-1].append(value_99)
                value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_98, value_99)
                _stmt_stack[-1].append(value_100)
                value_101 = _Cell(value_100)
                _stmt_stack[-1].append(value_101)
                value_102 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_101)
            except (_Return, _Thrown) as _stmt_error:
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
                value_103 = local_t2p_l31_c45a39a612_16
                value_104 = _Cell(value_103)
                _stmt_stack[-1].append(value_104)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_105 = local_t2p_l30_f4b3324412_12
                        value_106 = _Cell(value_105)
                        _stmt_stack[-1].append(value_106)
                        value_107 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = _Cell("__originalRun")
                        _stmt_stack[-1].append(value_109)
                        value_110 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_108, value_109)
                        _stmt_stack[-1].append(value_110)
                        local_t2p_l39_f5e4bdac94_110 = value_110
                        _roots.scopes[-1].append(local_t2p_l39_f5e4bdac94_110)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = local_t2p_l39_f5e4bdac94_110
                    value_113 = value_112.tag
                    value_114 = value_113 == 0
                    value_115 = value_114
                    if not value_114:
                        value_116 = local_t2p_l39_f5e4bdac94_110
                        value_117 = value_116.tag
                        value_118 = value_117 == 1
                        value_115 = value_118
                    if value_115:
                        value_120 = local_t2p_l30_f4b3324412_12
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_119 = value_122
                    else:
                        value_123 = local_t2p_l39_f5e4bdac94_110
                        value_119 = value_123
                    value_124 = _roots.keep(value_119)
                value_125 = _Cell(value_124)
                _stmt_stack[-1].append(value_125)
                value_126 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_104, value_125)
            except (_Return, _Thrown) as _stmt_error:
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
                value_127 = local_t2p_l32_adacdc6612_20
                value_128 = _Cell(value_127)
                _stmt_stack[-1].append(value_128)
                value_129 = _Cell("wrapped")
                _stmt_stack[-1].append(value_129)
                value_130 = _Cell(2.0)
                _stmt_stack[-1].append(value_130)
                value_131 = _Cell("(payload, ctx) => {\n        if (ctx?.async ||\n            ctx?.direction === \"backward\" ||\n            ctx?.skipChecks ||\n            ctx?.[FALLBACK_FLAG]) {\n            return originalRun(payload, ctx);\n        }\n        // A memoized back-edge: only the runtime can close a reference cycle, and a transform on one must raise $ZodCyclicError from its own parse.\n        if (ctx && isBackEdge(ctx, payload.value)) {\n            return originalRun(payload, ctx);\n        }\n        const out = parser(payload.value);\n        if (out !== INVALID) {\n            payload.value = out;\n            return payload;\n        }\n        // Mark this parse as runtime-driven: under global mode every nested schema carries its own compiled wrapper, and without the flag the parent's runtime fallback re-enters each child's fast path, running user callbacks a third time on invalid input.\n        if (ctx)\n            ctx[FALLBACK_FLAG] = true;\n        return originalRun(payload, ctx);\n    }")
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell(False)
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = local_t2p_l28_fa5f01525c_4.get()
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = local_t2p_l31_c45a39a612_16
                value_137 = _Cell(value_136)
                _stmt_stack[-1].append(value_137)
                def value_138(capture0, capture1):
                    def invoke(argument2, argument3, argument4, argument5):
                        return unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6(state, capture0, capture1, _Cell(argument2), _Cell(argument3), _Cell(argument4), _Cell(argument5))
                    def clone():
                        value_139 = capture0.get()
                        value_140 = _storage._copy_e18b50ad06c684(value_139, True)
                        value_141 = _Cell(value_140)
                        value_142 = capture1.get()
                        value_143 = _Cell(value_142)
                        return value_138(value_141, value_143)
                    return _Function(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6, invoke, clone, state._function_code(unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_0ad52b97e6), (state, capture0, capture1,))
                value_144 = _roots.keep(value_138(value_135, value_137))
                value_145 = _Cell(value_144)
                _stmt_stack[-1].append(value_145)
                value_146 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_129, value_130, value_131, value_132, value_133, value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_128, value_147)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_149 = local_t2p_l32_adacdc6612_20
                        value_150 = _Cell(value_149)
                        _stmt_stack[-1].append(value_150)
                        value_151 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_150)
                        _stmt_stack[-1].append(value_151)
                        local_t2p_l40_8779ef86a9_151 = value_151
                        _roots.scopes[-1].append(local_t2p_l40_8779ef86a9_151)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_153 = "__originalRun"
                        value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                        local_t2p_l41_2e65edf862_154 = value_154
                        _roots.scopes[-1].append(local_t2p_l41_2e65edf862_154)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_156 = local_t2p_l31_c45a39a612_16
                            value_157 = _Cell(value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_157)
                            _stmt_stack[-1].append(value_158)
                            local_t2p_l42_cf6373f4d7_158 = value_158
                            _roots.scopes[-1].append(local_t2p_l42_cf6373f4d7_158)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_160 = local_t2p_l40_8779ef86a9_151
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = local_t2p_l41_2e65edf862_154
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = local_t2p_l42_cf6373f4d7_158
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = _Cell(True)
                            _stmt_stack[-1].append(value_166)
                            value_167 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_161, value_163, value_165, value_166)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_168 = local_t2p_l42_cf6373f4d7_158
                        value_169 = value_168
                    value_170 = _roots.keep(value_169)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_171 = local_t2p_l29_4c5d1997b2_8
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_172)
                        _stmt_stack[-1].append(value_173)
                        value_174 = _Cell(value_173)
                        _stmt_stack[-1].append(value_174)
                        value_175 = _Cell("_zod")
                        _stmt_stack[-1].append(value_175)
                        value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                        _stmt_stack[-1].append(value_176)
                        value_177 = _Cell(value_176)
                        _stmt_stack[-1].append(value_177)
                        value_178 = _Cell("bag")
                        _stmt_stack[-1].append(value_178)
                        value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                        _stmt_stack[-1].append(value_179)
                        local_t2p_l43_afdf41e8b9_179 = value_179
                        _roots.scopes[-1].append(local_t2p_l43_afdf41e8b9_179)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_181 = "fallbackRun"
                        value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_181,))
                        local_t2p_l44_98e87f3811_182 = value_182
                        _roots.scopes[-1].append(local_t2p_l44_98e87f3811_182)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_184 = local_t2p_l31_c45a39a612_16
                            value_185 = _Cell(value_184)
                            _stmt_stack[-1].append(value_185)
                            value_186 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_185)
                            _stmt_stack[-1].append(value_186)
                            local_t2p_l45_43479e4ff3_186 = value_186
                            _roots.scopes[-1].append(local_t2p_l45_43479e4ff3_186)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_188 = local_t2p_l43_afdf41e8b9_179
                            value_189 = _Cell(value_188)
                            _stmt_stack[-1].append(value_189)
                            value_190 = local_t2p_l44_98e87f3811_182
                            value_191 = _Cell(value_190)
                            _stmt_stack[-1].append(value_191)
                            value_192 = local_t2p_l45_43479e4ff3_186
                            value_193 = _Cell(value_192)
                            _stmt_stack[-1].append(value_193)
                            value_194 = _Cell(True)
                            _stmt_stack[-1].append(value_194)
                            value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_189, value_191, value_193, value_194)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_196 = local_t2p_l45_43479e4ff3_186
                        value_197 = value_196
                    value_198 = _roots.keep(value_197)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_199 = local_t2p_l29_4c5d1997b2_8
                        value_200 = _Cell(value_199)
                        _stmt_stack[-1].append(value_200)
                        value_201 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_200)
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _Cell("_zod")
                        _stmt_stack[-1].append(value_203)
                        value_204 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_202, value_203)
                        _stmt_stack[-1].append(value_204)
                        value_205 = _Cell(value_204)
                        _stmt_stack[-1].append(value_205)
                        value_206 = _Cell("bag")
                        _stmt_stack[-1].append(value_206)
                        value_207 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_205, value_206)
                        _stmt_stack[-1].append(value_207)
                        local_t2p_l46_1d7e83e9bb_207 = value_207
                        _roots.scopes[-1].append(local_t2p_l46_1d7e83e9bb_207)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_209 = "validator"
                        value_210 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_209,))
                        local_t2p_l47_e24738c294_210 = value_210
                        _roots.scopes[-1].append(local_t2p_l47_e24738c294_210)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_212 = local_t2p_l28_fa5f01525c_4.get()
                            local_t2p_l48_6e13c3f6c3_212 = value_212
                            _roots.scopes[-1].append(local_t2p_l48_6e13c3f6c3_212)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_214 = local_t2p_l46_1d7e83e9bb_207
                            value_215 = _Cell(value_214)
                            _stmt_stack[-1].append(value_215)
                            value_216 = local_t2p_l47_e24738c294_210
                            value_217 = _Cell(value_216)
                            _stmt_stack[-1].append(value_217)
                            value_218 = local_t2p_l48_6e13c3f6c3_212
                            value_219 = _Cell(value_218)
                            _stmt_stack[-1].append(value_219)
                            value_220 = _Cell(True)
                            _stmt_stack[-1].append(value_220)
                            value_221 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_215, value_217, value_219, value_220)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_222 = local_t2p_l48_6e13c3f6c3_212
                        value_223 = value_222
                    value_224 = _roots.keep(value_223)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_225 = local_t2p_l29_4c5d1997b2_8
                        value_226 = _Cell(value_225)
                        _stmt_stack[-1].append(value_226)
                        value_227 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_226)
                        _stmt_stack[-1].append(value_227)
                        value_228 = _Cell(value_227)
                        _stmt_stack[-1].append(value_228)
                        value_229 = _Cell("_zod")
                        _stmt_stack[-1].append(value_229)
                        value_230 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_228, value_229)
                        _stmt_stack[-1].append(value_230)
                        local_t2p_l49_dfa465f779_230 = value_230
                        _roots.scopes[-1].append(local_t2p_l49_dfa465f779_230)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_232 = "run"
                        value_233 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_232,))
                        local_t2p_l50_a93244f920_233 = value_233
                        _roots.scopes[-1].append(local_t2p_l50_a93244f920_233)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_235 = local_t2p_l32_adacdc6612_20
                            value_236 = _Cell(value_235)
                            _stmt_stack[-1].append(value_236)
                            value_237 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_236)
                            _stmt_stack[-1].append(value_237)
                            local_t2p_l51_495981ac44_237 = value_237
                            _roots.scopes[-1].append(local_t2p_l51_495981ac44_237)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_239 = local_t2p_l49_dfa465f779_230
                            value_240 = _Cell(value_239)
                            _stmt_stack[-1].append(value_240)
                            value_241 = local_t2p_l50_a93244f920_233
                            value_242 = _Cell(value_241)
                            _stmt_stack[-1].append(value_242)
                            value_243 = local_t2p_l51_495981ac44_237
                            value_244 = _Cell(value_243)
                            _stmt_stack[-1].append(value_244)
                            value_245 = _Cell(True)
                            _stmt_stack[-1].append(value_245)
                            value_246 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_240, value_242, value_244, value_245)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_247 = local_t2p_l51_495981ac44_237
                        value_248 = value_247
                    value_249 = _roots.keep(value_248)
            except (_Return, _Thrown) as _stmt_error:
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
                value_250 = local_t2p_l30_f4b3324412_12
                value_251 = _Cell(value_250)
                _stmt_stack[-1].append(value_251)
                value_252 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_251)
                _stmt_stack[-1].append(value_252)
                value_253 = _Cell(value_252)
                _stmt_stack[-1].append(value_253)
                value_254 = _Cell("__originalRun")
                _stmt_stack[-1].append(value_254)
                value_255 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_253, value_254)
                _stmt_stack[-1].append(value_255)
                value_256 = _Cell(value_255)
                _stmt_stack[-1].append(value_256)
                value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_256)
                value_258 = not (value_257)
                value_259 = value_258
                value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_259,))
                _stmt_stack[-1].append(value_260)
                value_261 = _Cell(value_260)
                _stmt_stack[-1].append(value_261)
                value_262 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_261)
                if value_262:
                    _stmt_stack.append([])
                    try:
                        value_263 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:7092")
                        _stmt_stack[-1].append(value_263)
                        value_264 = _Cell("installCompiledUserMethods")
                        _stmt_stack[-1].append(value_264)
                        value_265 = _Cell(3.0)
                        _stmt_stack[-1].append(value_265)
                        value_266 = _Cell("function installCompiledUserMethods(target, source, parser) {\n    const targetAny = target;\n    const sourceAny = source;\n    if (typeof sourceAny.safeParse === \"function\") {\n        const originalSafeParse = sourceAny.safeParse;\n        targetAny.safeParse = (data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return { success: true, data: out };\n            }\n            return originalSafeParse(data, params);\n        };\n    }\n    if (typeof sourceAny.parse === \"function\") {\n        const originalParse = sourceAny.parse;\n        targetAny.parse = (data, params) => {\n            const out = parser(data);\n            if (out !== INVALID) {\n                return out;\n            }\n            return originalParse(data, params);\n        };\n    }\n}")
                        _stmt_stack[-1].append(value_266)
                        value_267 = _Cell(True)
                        _stmt_stack[-1].append(value_267)
                        value_268 = _Cell(True)
                        _stmt_stack[-1].append(value_268)
                        def value_269():
                            def invoke(argument0, argument1, argument2, argument3):
                                return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                            def clone():
                                return value_269()
                            return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_3a7388fdbc), (state, ))
                        value_270 = _roots.keep(value_269())
                        value_271 = _Cell(value_270)
                        _stmt_stack[-1].append(value_271)
                        value_272 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_263, value_264, value_265, value_266, value_267, value_268, value_271)
                        _stmt_stack[-1].append(value_272)
                        value_273 = _Cell(value_272)
                        _stmt_stack[-1].append(value_273)
                        value_274 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_274)
                        value_275 = _Cell(value_274)
                        _stmt_stack[-1].append(value_275)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_276 = local_t2p_l29_4c5d1997b2_8
                                value_277 = _Cell(value_276)
                                _stmt_stack[-1].append(value_277)
                                value_278 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_277)
                                _stmt_stack[-1].append(value_278)
                                value_279 = _Cell(value_278)
                                _stmt_stack[-1].append(value_279)
                                value_280 = local_t2p_l27_bbe1d21ecf_3.get()
                                _stmt_stack[-1].append(value_280)
                                value_281 = _Cell(value_280)
                                _stmt_stack[-1].append(value_281)
                                value_282 = local_t2p_l28_fa5f01525c_4.get()
                                _stmt_stack[-1].append(value_282)
                                value_283 = _Cell(value_282)
                                _stmt_stack[-1].append(value_283)
                                value_284 = _roots.keep(_Vector([value_279, value_281, value_283], 3))
                                local_t2p_l52_4223434bf1_284 = _roots.bind(_Cell(value_284))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_286 = _roots.keep(local_t2p_l52_4223434bf1_284)
                            value_287 = value_286
                        value_288 = _Cell(value_287)
                        _stmt_stack[-1].append(value_288)
                        value_289 = _Cell("installCompiledUserMethods")
                        _stmt_stack[-1].append(value_289)
                        value_290 = _Cell(True)
                        _stmt_stack[-1].append(value_290)
                        value_291 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_273, value_275, value_288, value_289, value_290)
                        _stmt_stack[-1].append(value_291)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_292 = local_t2p_l29_4c5d1997b2_8
                value_293 = _Cell(value_292)
                _stmt_stack[-1].append(value_293)
                value_294 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_293)
                _stmt_stack[-1].append(value_294)
                raise _Return(value_294)
            except (_Return, _Thrown) as _stmt_error:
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
                value_295 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_295)
                raise _Return(value_295)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011 = False
def fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011(state, local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011, unit_232313f05355, unit_3d0c4d3b503e, unit_4d89f1d7a209, unit_7b3fe7ddb961, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_f26e38a011 = True
    with state._heap.frame(state, (local_t2p_l131_8161343142_0, local_t2p_l132_5f21fb8a24_1, local_t2p_l133_93c8fd8dd5_2, local_t2p_l134_a802cd0be7_3, local_t2p_l135_096085a258_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = _Cell("name")
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(False)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_6, value_7)
                _stmt_stack[-1].append(value_8)
                local_t2p_l136_ae846fa7aa_8 = value_8
                _roots.scopes[-1].append(local_t2p_l136_ae846fa7aa_8)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_10 = local_t2p_l134_a802cd0be7_3.get()
                        _stmt_stack[-1].append(value_10)
                        value_11 = _Cell(value_10)
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell("constants")
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_11, value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_14)
                        _stmt_stack[-1].append(value_15)
                        local_t2p_l137_81d478ef98_15 = _roots.bind(_Cell(value_15))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_17 = local_t2p_l137_81d478ef98_15.get()
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(0.0)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_18, value_19)
                        local_t2p_l138_ca7e7b6362_20 = value_20
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_24 = local_t2p_l138_ca7e7b6362_20
                                            value_25 = value_24 >= 0.0
                                            value_26 = value_25
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_26:
                                            break
                                        try:
                                            def value_27():
                                                nonlocal local_t2p_l138_ca7e7b6362_20
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_28 = local_t2p_l137_81d478ef98_15.get()
                                                        _stmt_stack[-1].append(value_28)
                                                        value_29 = _Cell(value_28)
                                                        _stmt_stack[-1].append(value_29)
                                                        value_30 = local_t2p_l138_ca7e7b6362_20
                                                        value_31 = _Cell(value_30)
                                                        _stmt_stack[-1].append(value_31)
                                                        value_32 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_29, value_31)
                                                        _stmt_stack[-1].append(value_32)
                                                        value_33 = _Cell(value_32)
                                                        _stmt_stack[-1].append(value_33)
                                                        value_34 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_33)
                                                        _stmt_stack[-1].append(value_34)
                                                        local_t2p_l139_5521bc3a57_34 = _roots.bind(_Cell(value_34))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l140_e536a2cffc_35 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_37 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_39 = local_t2p_l139_5521bc3a57_34.get()
                                                                            _stmt_stack[-1].append(value_39)
                                                                            value_40 = _Cell(value_39)
                                                                            _stmt_stack[-1].append(value_40)
                                                                            value_41 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_41)
                                                                            value_42 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_40, value_41)
                                                                            _stmt_stack[-1].append(value_42)
                                                                            local_t2p_l140_e536a2cffc_35.value = value_42
                                                                    except _Thrown as value_38:
                                                                        if value_38.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l141_870182163f_42 = _roots.bind(_Cell(value_38.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_44 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_46():
                                                                                                nonlocal local_t2p_l138_ca7e7b6362_20
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_47 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_49 = local_t2p_l139_5521bc3a57_34.get()
                                                                                                                _stmt_stack[-1].append(value_49)
                                                                                                                value_50 = _Cell(value_49)
                                                                                                                _stmt_stack[-1].append(value_50)
                                                                                                                value_51 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_50)
                                                                                                        except _Thrown as value_48:
                                                                                                            if value_48.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l142_7614050236_51 = _roots.bind(_Cell(value_48.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_48:
                                                                                                        value_47 = value_48
                                                                                                    if not isinstance(value_47, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_47):
                                                                                                                pass
                                                                                                        except BaseException as value_48:
                                                                                                            value_47 = value_48
                                                                                                    if value_47 is not None:
                                                                                                        raise value_47
                                                                                            value_46()
                                                                                        except _Thrown as value_45:
                                                                                            if value_45.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l143_6d81c35155_52 = _roots.bind(_Cell(value_45.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_45:
                                                                                        value_44 = value_45
                                                                                    if not isinstance(value_44, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_44):
                                                                                                pass
                                                                                        except BaseException as value_45:
                                                                                            value_44 = value_45
                                                                                    if value_44 is not None:
                                                                                        raise value_44
                                                                                with _roots.heap.statement_context:
                                                                                    value_54 = local_t2p_l141_870182163f_42.get()
                                                                                    _stmt_stack[-1].append(value_54)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_54, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_38:
                                                                    value_37 = value_38
                                                                if not isinstance(value_37, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_37):
                                                                            pass
                                                                    except BaseException as value_38:
                                                                        value_37 = value_38
                                                                if value_37 is not None:
                                                                    raise value_37
                                                            value_55 = local_t2p_l140_e536a2cffc_35.get()
                                                            _stmt_stack[-1].append(value_55)
                                                            value_56 = value_55
                                                        local_t2p_l144_afba9a0f90_56 = value_56
                                                        _roots.scopes[-1].append(local_t2p_l144_afba9a0f90_56)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l145_0cd52f4c23_57 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_59 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_61 = local_t2p_l139_5521bc3a57_34.get()
                                                                            _stmt_stack[-1].append(value_61)
                                                                            value_62 = _Cell(value_61)
                                                                            _stmt_stack[-1].append(value_62)
                                                                            value_63 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_63)
                                                                            value_64 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_62, value_63)
                                                                            _stmt_stack[-1].append(value_64)
                                                                            local_t2p_l145_0cd52f4c23_57.value = value_64
                                                                    except _Thrown as value_60:
                                                                        if value_60.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l146_e0c98ecf34_64 = _roots.bind(_Cell(value_60.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_66 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_68():
                                                                                                nonlocal local_t2p_l138_ca7e7b6362_20
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_69 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_71 = local_t2p_l139_5521bc3a57_34.get()
                                                                                                                _stmt_stack[-1].append(value_71)
                                                                                                                value_72 = _Cell(value_71)
                                                                                                                _stmt_stack[-1].append(value_72)
                                                                                                                value_73 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_72)
                                                                                                        except _Thrown as value_70:
                                                                                                            if value_70.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l147_f90dc91665_73 = _roots.bind(_Cell(value_70.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_70:
                                                                                                        value_69 = value_70
                                                                                                    if not isinstance(value_69, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_69):
                                                                                                                pass
                                                                                                        except BaseException as value_70:
                                                                                                            value_69 = value_70
                                                                                                    if value_69 is not None:
                                                                                                        raise value_69
                                                                                            value_68()
                                                                                        except _Thrown as value_67:
                                                                                            if value_67.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l148_6d4368a803_74 = _roots.bind(_Cell(value_67.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_67:
                                                                                        value_66 = value_67
                                                                                    if not isinstance(value_66, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_66):
                                                                                                pass
                                                                                        except BaseException as value_67:
                                                                                            value_66 = value_67
                                                                                    if value_66 is not None:
                                                                                        raise value_66
                                                                                with _roots.heap.statement_context:
                                                                                    value_76 = local_t2p_l146_e0c98ecf34_64.get()
                                                                                    _stmt_stack[-1].append(value_76)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_76, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_60:
                                                                    value_59 = value_60
                                                                if not isinstance(value_59, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_59):
                                                                            pass
                                                                    except BaseException as value_60:
                                                                        value_59 = value_60
                                                                if value_59 is not None:
                                                                    raise value_59
                                                            value_77 = local_t2p_l145_0cd52f4c23_57.get()
                                                            _stmt_stack[-1].append(value_77)
                                                            value_78 = value_77
                                                        local_t2p_l149_a3697c3e83_78 = value_78
                                                        _roots.scopes[-1].append(local_t2p_l149_a3697c3e83_78)
                                                    with _roots.heap.statement_context:
                                                        value_80 = local_t2p_l139_5521bc3a57_34.get()
                                                        _stmt_stack[-1].append(value_80)
                                                        value_81 = _Cell(value_80)
                                                        _stmt_stack[-1].append(value_81)
                                                        value_82 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_81, value_82)
                                                    with _roots.heap.statement_context:
                                                        value_84 = local_t2p_l149_a3697c3e83_78
                                                        value_85 = _Cell(value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        value_86 = local_t2p_l135_096085a258_4.get()
                                                        _stmt_stack[-1].append(value_86)
                                                        value_87 = _Cell(value_86)
                                                        _stmt_stack[-1].append(value_87)
                                                        value_88 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_85, value_87)
                                                        value_89 = value_88
                                                        value_90 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_89,))
                                                        _stmt_stack[-1].append(value_90)
                                                        value_91 = _Cell(value_90)
                                                        _stmt_stack[-1].append(value_91)
                                                        value_92 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_91)
                                                        if value_92:
                                                            with _roots.heap.statement_context:
                                                                value_93 = local_t2p_l144_afba9a0f90_56
                                                                raise _Return(value_93)
                                                        else:
                                                            pass
                                            value_27()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_94():
                                                nonlocal local_t2p_l138_ca7e7b6362_20
                                                _stmt_stack.append([])
                                                try:
                                                    value_95 = local_t2p_l137_81d478ef98_15.get()
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _Cell(value_95)
                                                    _stmt_stack[-1].append(value_96)
                                                    value_97 = local_t2p_l138_ca7e7b6362_20
                                                    value_98 = value_97 + 1.0
                                                    value_99 = _Cell(value_98)
                                                    _stmt_stack[-1].append(value_99)
                                                    value_100 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_96, value_99)
                                                    local_t2p_l138_ca7e7b6362_20 = value_100
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_94()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_23:
                                if value_23.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l150_e87f8ce08f_100 = _roots.bind(_Cell(value_23.value))
                                        with _roots.heap.statement_context:
                                            value_102 = None
                                            try:
                                                try:
                                                    def value_104():
                                                        nonlocal local_t2p_l138_ca7e7b6362_20
                                                        with _roots.heap.statement_context:
                                                            value_105 = local_t2p_l137_81d478ef98_15.get()
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_106)
                                                    value_104()
                                                except _Thrown as value_103:
                                                    if value_103.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l151_9fc4f6207a_107 = _roots.bind(_Cell(value_103.value))
                                                    else:
                                                        raise
                                            except BaseException as value_103:
                                                value_102 = value_103
                                            if not isinstance(value_102, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_102):
                                                        pass
                                                except BaseException as value_103:
                                                    value_102 = value_103
                                            if value_102 is not None:
                                                raise value_102
                                        _stmt_stack.append([])
                                        try:
                                            value_109 = local_t2p_l150_e87f8ce08f_100.get()
                                            _stmt_stack[-1].append(value_109)
                                            raise _Thrown("_exception_e18b50ad06c684", value_109, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_23:
                            value_22 = value_23
                        if not isinstance(value_22, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_22):
                                    _stmt_stack.append([])
                                    try:
                                        value_110 = local_t2p_l137_81d478ef98_15.get()
                                        _stmt_stack[-1].append(value_110)
                                        value_111 = _Cell(value_110)
                                        _stmt_stack[-1].append(value_111)
                                        value_112 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_111)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_23:
                                value_22 = value_23
                        if value_22 is not None:
                            raise value_22
            _stmt_stack.append([])
            try:
                value_113 = local_t2p_l136_ae846fa7aa_8
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = "c"
                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_115,))
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                with _roots.heap.scope_context:
                    try:
                        value_118 = local_t2p_l134_a802cd0be7_3.get()
                        local_t2p_l152_3241db987f_118 = value_118
                        _roots.scopes[-1].append(local_t2p_l152_3241db987f_118)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_120 = "constantCounter"
                        value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                        local_t2p_l153_32630c5be0_121 = value_121
                        _roots.scopes[-1].append(local_t2p_l153_32630c5be0_121)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_123 = local_t2p_l152_3241db987f_118
                        value_124 = _Cell(value_123)
                        _stmt_stack[-1].append(value_124)
                        value_125 = local_t2p_l153_32630c5be0_121
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_124, value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = _Cell(value_127)
                        _stmt_stack[-1].append(value_128)
                        value_129 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_128)
                        _stmt_stack[-1].append(value_129)
                        local_t2p_l154_d6377fcd0c_129 = value_129
                        _roots.scopes[-1].append(local_t2p_l154_d6377fcd0c_129)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_131 = local_t2p_l154_d6377fcd0c_129
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = _Cell(1.0)
                        _stmt_stack[-1].append(value_133)
                        value_134 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_132, value_133)
                        _stmt_stack[-1].append(value_134)
                        local_t2p_l155_a896252f35_134 = value_134
                        _roots.scopes[-1].append(local_t2p_l155_a896252f35_134)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_136 = local_t2p_l152_3241db987f_118
                        value_137 = _Cell(value_136)
                        _stmt_stack[-1].append(value_137)
                        value_138 = local_t2p_l153_32630c5be0_121
                        value_139 = _Cell(value_138)
                        _stmt_stack[-1].append(value_139)
                        value_140 = local_t2p_l155_a896252f35_134
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = _Cell(True)
                        _stmt_stack[-1].append(value_142)
                        value_143 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_137, value_139, value_141, value_142)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_144 = local_t2p_l154_d6377fcd0c_129
                    value_145 = value_144
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = _Cell(value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = ""
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_149,))
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_148, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_117, value_153)
                _stmt_stack[-1].append(value_154)
                value_155 = _Cell(value_154)
                _stmt_stack[-1].append(value_155)
                value_156 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_114, value_155)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_157 = local_t2p_l134_a802cd0be7_3.get()
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _Cell("constants")
                        _stmt_stack[-1].append(value_159)
                        value_160 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_158, value_159)
                        _stmt_stack[-1].append(value_160)
                        local_t2p_l156_cfe87aebb9_160 = value_160
                        _roots.scopes[-1].append(local_t2p_l156_cfe87aebb9_160)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_162 = local_t2p_l156_cfe87aebb9_160
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = "set"
                        value_165 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_164,))
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_163, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l157_50fb04dc1b_167 = value_167
                        _roots.scopes[-1].append(local_t2p_l157_50fb04dc1b_167)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_169 = local_t2p_l156_cfe87aebb9_160
                        value_170 = _Cell(value_169)
                        _stmt_stack[-1].append(value_170)
                        value_171 = local_t2p_l157_50fb04dc1b_167
                        value_172 = _Cell(value_171)
                        _stmt_stack[-1].append(value_172)
                        value_173 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_170, value_172)
                        _stmt_stack[-1].append(value_173)
                        local_t2p_l158_d72a5b5a82_173 = value_173
                        _roots.scopes[-1].append(local_t2p_l158_d72a5b5a82_173)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_175 = local_t2p_l158_d72a5b5a82_173
                    value_176 = _Cell(value_175)
                    _stmt_stack[-1].append(value_176)
                    value_177 = local_t2p_l156_cfe87aebb9_160
                    value_178 = _Cell(value_177)
                    _stmt_stack[-1].append(value_178)
                    value_179 = local_t2p_l157_50fb04dc1b_167
                    value_180 = _Cell(value_179)
                    _stmt_stack[-1].append(value_180)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_181 = local_t2p_l136_ae846fa7aa_8
                            value_182 = _Cell(value_181)
                            _stmt_stack[-1].append(value_182)
                            value_183 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_182)
                            _stmt_stack[-1].append(value_183)
                            value_184 = _Cell(value_183)
                            _stmt_stack[-1].append(value_184)
                            value_185 = local_t2p_l135_096085a258_4.get()
                            _stmt_stack[-1].append(value_185)
                            value_186 = _Cell(value_185)
                            _stmt_stack[-1].append(value_186)
                            value_187 = _roots.keep(_Vector([value_184, value_186], 2))
                            local_t2p_l159_6525af1b89_187 = _roots.bind(_Cell(value_187))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_189 = _roots.keep(local_t2p_l159_6525af1b89_187)
                        value_190 = value_189
                    value_191 = _Cell(value_190)
                    _stmt_stack[-1].append(value_191)
                    value_192 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_176, value_178, value_180, value_191)
                    _stmt_stack[-1].append(value_192)
                    value_193 = value_192
            except (_Return, _Thrown) as _stmt_error:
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
                value_194 = local_t2p_l136_ae846fa7aa_8
                value_195 = _Cell(value_194)
                _stmt_stack[-1].append(value_195)
                value_196 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_195)
                _stmt_stack[-1].append(value_196)
                raise _Return(value_196)
            except (_Return, _Thrown) as _stmt_error:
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
                value_197 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_197)
                raise _Return(value_197)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6 = False
def fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6(state, local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1, local_t2p_l933_33669da8e1_2, local_t2p_l934_aad8be63d6_3, local_t2p_l935_a115a2bb49_4, local_t2p_l936_06c9f58fca_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6, unit_31073c9e2e5f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_44879b55c6 = True
    with state._heap.frame(state, (local_t2p_l931_ee078de018_0, local_t2p_l932_91bedf4b7a_1, local_t2p_l933_33669da8e1_2, local_t2p_l934_aad8be63d6_3, local_t2p_l935_a115a2bb49_4, local_t2p_l936_06c9f58fca_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("def")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l937_05a72c8605_9 = value_9
                _roots.scopes[-1].append(local_t2p_l937_05a72c8605_9)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_11 = local_t2p_l934_aad8be63d6_3.get()
                        local_t2p_l938_4acf75f896_11 = value_11
                        _roots.scopes[-1].append(local_t2p_l938_4acf75f896_11)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_13 = local_t2p_l938_4acf75f896_11
                        value_14 = _Cell(value_13)
                        _stmt_stack[-1].append(value_14)
                        value_15 = "write"
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_17 = _Cell(value_16)
                        _stmt_stack[-1].append(value_17)
                        value_18 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_14, value_17)
                        _stmt_stack[-1].append(value_18)
                        local_t2p_l939_cbe7f05893_18 = value_18
                        _roots.scopes[-1].append(local_t2p_l939_cbe7f05893_18)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_20 = local_t2p_l938_4acf75f896_11
                        value_21 = _Cell(value_20)
                        _stmt_stack[-1].append(value_21)
                        value_22 = local_t2p_l939_cbe7f05893_18
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_21, value_23)
                        _stmt_stack[-1].append(value_24)
                        local_t2p_l940_d44095e315_24 = value_24
                        _roots.scopes[-1].append(local_t2p_l940_d44095e315_24)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_26 = local_t2p_l940_d44095e315_24
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = local_t2p_l938_4acf75f896_11
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l939_cbe7f05893_18
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_32 = "if (typeof "
                            value_33 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_32,))
                            _stmt_stack[-1].append(value_33)
                            value_34 = _Cell(value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = local_t2p_l936_06c9f58fca_5.get()
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = " !== \"bigint\") return INVALID;"
                            value_40 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_39,))
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_38, value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _Cell(value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_34, value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _roots.keep(_Vector([value_45], 1))
                            local_t2p_l941_c4eb588b19_46 = _roots.bind(_Cell(value_46))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_48 = _roots.keep(local_t2p_l941_c4eb588b19_46)
                        value_49 = value_48
                    value_50 = _Cell(value_49)
                    _stmt_stack[-1].append(value_50)
                    value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_27, value_29, value_31, value_50)
                    _stmt_stack[-1].append(value_51)
                    value_52 = value_51
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l937_05a72c8605_9
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l935_a115a2bb49_4.get()
                _stmt_stack[-1].append(value_55)
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = _Cell("_zod")
                _stmt_stack[-1].append(value_57)
                value_58 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_56, value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell(value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell("def")
                _stmt_stack[-1].append(value_60)
                value_61 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_59, value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = _Cell(value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_62)
            except (_Return, _Thrown) as _stmt_error:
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
                value_64 = local_t2p_l937_05a72c8605_9
                value_65 = _Cell(value_64)
                _stmt_stack[-1].append(value_65)
                value_66 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_65)
                _stmt_stack[-1].append(value_66)
                value_67 = _Cell(value_66)
                _stmt_stack[-1].append(value_67)
                value_68 = _Cell("format")
                _stmt_stack[-1].append(value_68)
                value_69 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_67, value_68)
                _stmt_stack[-1].append(value_69)
                value_70 = _Cell(value_69)
                _stmt_stack[-1].append(value_70)
                value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_70)
                if value_71:
                    with _roots.heap.statement_context:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_72 = local_t2p_l937_05a72c8605_9
                                value_73 = _Cell(value_72)
                                _stmt_stack[-1].append(value_73)
                                value_74 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_73)
                                _stmt_stack[-1].append(value_74)
                                value_75 = _Cell(value_74)
                                _stmt_stack[-1].append(value_75)
                                value_76 = _Cell("format")
                                _stmt_stack[-1].append(value_76)
                                value_77 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_75, value_76)
                                _stmt_stack[-1].append(value_77)
                                local_t2p_l942_ac09700e8a_77 = _roots.bind(_Cell(value_77))
                            except (_Return, _Thrown) as _stmt_error:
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
                                local_t2p_l943_4bfd2f2df0_78 = 2
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            with _roots.heap.statement_context:
                                value_80 = None
                                try:
                                    try:
                                        def value_82():
                                            nonlocal local_t2p_l943_4bfd2f2df0_78
                                            with _roots.heap.statement_context:
                                                value_83 = local_t2p_l943_4bfd2f2df0_78
                                                value_84 = value_83 == 2
                                                value_85 = value_84
                                                if value_84:
                                                    value_86 = local_t2p_l942_ac09700e8a_77.get()
                                                    _stmt_stack[-1].append(value_86)
                                                    value_87 = "int64"
                                                    value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_87,))
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = _storage._equal_e18b50ad06c684(value_86, value_88)
                                                    value_85 = value_89
                                                if value_85:
                                                    try:
                                                        local_t2p_l943_4bfd2f2df0_78 = 0
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_90 = local_t2p_l943_4bfd2f2df0_78
                                                value_91 = value_90 == 2
                                                value_92 = value_91
                                                if value_91:
                                                    value_93 = local_t2p_l942_ac09700e8a_77.get()
                                                    _stmt_stack[-1].append(value_93)
                                                    value_94 = "uint64"
                                                    value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                                                    _stmt_stack[-1].append(value_95)
                                                    value_96 = _storage._equal_e18b50ad06c684(value_93, value_95)
                                                    value_92 = value_96
                                                if value_92:
                                                    try:
                                                        local_t2p_l943_4bfd2f2df0_78 = 1
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_97 = local_t2p_l943_4bfd2f2df0_78
                                                value_98 = value_97 <= 0
                                                if value_98:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_99 = local_t2p_l934_aad8be63d6_3.get()
                                                                local_t2p_l944_216d3a158f_99 = value_99
                                                                _roots.scopes[-1].append(local_t2p_l944_216d3a158f_99)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_101 = local_t2p_l944_216d3a158f_99
                                                                value_102 = _Cell(value_101)
                                                                _stmt_stack[-1].append(value_102)
                                                                value_103 = "write"
                                                                value_104 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_103,))
                                                                _stmt_stack[-1].append(value_104)
                                                                value_105 = _Cell(value_104)
                                                                _stmt_stack[-1].append(value_105)
                                                                value_106 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_102, value_105)
                                                                _stmt_stack[-1].append(value_106)
                                                                local_t2p_l945_8ae1cd3c16_106 = value_106
                                                                _roots.scopes[-1].append(local_t2p_l945_8ae1cd3c16_106)
                                                            with _roots.heap.statement_context:
                                                                value_108 = local_t2p_l944_216d3a158f_99
                                                                value_109 = _Cell(value_108)
                                                                _stmt_stack[-1].append(value_109)
                                                                value_110 = local_t2p_l945_8ae1cd3c16_106
                                                                value_111 = _Cell(value_110)
                                                                _stmt_stack[-1].append(value_111)
                                                                value_112 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_109, value_111)
                                                                _stmt_stack[-1].append(value_112)
                                                                local_t2p_l946_98d75d0a2a_112 = value_112
                                                                _roots.scopes[-1].append(local_t2p_l946_98d75d0a2a_112)
                                                            value_114 = local_t2p_l946_98d75d0a2a_112
                                                            value_115 = _Cell(value_114)
                                                            _stmt_stack[-1].append(value_115)
                                                            value_116 = local_t2p_l944_216d3a158f_99
                                                            value_117 = _Cell(value_116)
                                                            _stmt_stack[-1].append(value_117)
                                                            value_118 = local_t2p_l945_8ae1cd3c16_106
                                                            value_119 = _Cell(value_118)
                                                            _stmt_stack[-1].append(value_119)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_120 = "if ("
                                                                    value_121 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_120,))
                                                                    _stmt_stack[-1].append(value_121)
                                                                    value_122 = _Cell(value_121)
                                                                    _stmt_stack[-1].append(value_122)
                                                                    value_123 = local_t2p_l936_06c9f58fca_5.get()
                                                                    _stmt_stack[-1].append(value_123)
                                                                    value_124 = _Cell(value_123)
                                                                    _stmt_stack[-1].append(value_124)
                                                                    value_125 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_124)
                                                                    _stmt_stack[-1].append(value_125)
                                                                    value_126 = _Cell(value_125)
                                                                    _stmt_stack[-1].append(value_126)
                                                                    value_127 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_122, value_126)
                                                                    _stmt_stack[-1].append(value_127)
                                                                    value_128 = _Cell(value_127)
                                                                    _stmt_stack[-1].append(value_128)
                                                                    value_129 = " < -9223372036854775808n || "
                                                                    value_130 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_129,))
                                                                    _stmt_stack[-1].append(value_130)
                                                                    value_131 = _Cell(value_130)
                                                                    _stmt_stack[-1].append(value_131)
                                                                    value_132 = local_t2p_l936_06c9f58fca_5.get()
                                                                    _stmt_stack[-1].append(value_132)
                                                                    value_133 = _Cell(value_132)
                                                                    _stmt_stack[-1].append(value_133)
                                                                    value_134 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_133)
                                                                    _stmt_stack[-1].append(value_134)
                                                                    value_135 = _Cell(value_134)
                                                                    _stmt_stack[-1].append(value_135)
                                                                    value_136 = " > 9223372036854775807n) return INVALID;"
                                                                    value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_136,))
                                                                    _stmt_stack[-1].append(value_137)
                                                                    value_138 = _Cell(value_137)
                                                                    _stmt_stack[-1].append(value_138)
                                                                    value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_135, value_138)
                                                                    _stmt_stack[-1].append(value_139)
                                                                    value_140 = _Cell(value_139)
                                                                    _stmt_stack[-1].append(value_140)
                                                                    value_141 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_131, value_140)
                                                                    _stmt_stack[-1].append(value_141)
                                                                    value_142 = _Cell(value_141)
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_128, value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = _Cell(value_143)
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = _roots.keep(_Vector([value_144], 1))
                                                                    local_t2p_l947_dfaeb78d22_145 = _roots.bind(_Cell(value_145))
                                                                value_147 = _roots.keep(local_t2p_l947_dfaeb78d22_145)
                                                                value_148 = value_147
                                                            value_149 = _Cell(value_148)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_115, value_117, value_119, value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = value_150
                                                    with _roots.heap.statement_context:
                                                        value_152 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_653aeed2b2._empty_0
                                                        _stmt_stack[-1].append(value_152)
                                                        raise _Thrown("_exception_45c5d77ee01c96", value_152, True)
                                                else:
                                                    pass
                                            with _roots.heap.statement_context:
                                                value_153 = local_t2p_l943_4bfd2f2df0_78
                                                value_154 = value_153 <= 1
                                                if value_154:
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_155 = local_t2p_l934_aad8be63d6_3.get()
                                                                local_t2p_l948_6a49b6293e_155 = value_155
                                                                _roots.scopes[-1].append(local_t2p_l948_6a49b6293e_155)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_157 = local_t2p_l948_6a49b6293e_155
                                                                value_158 = _Cell(value_157)
                                                                _stmt_stack[-1].append(value_158)
                                                                value_159 = "write"
                                                                value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                                                _stmt_stack[-1].append(value_160)
                                                                value_161 = _Cell(value_160)
                                                                _stmt_stack[-1].append(value_161)
                                                                value_162 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_158, value_161)
                                                                _stmt_stack[-1].append(value_162)
                                                                local_t2p_l949_8b2ab5495f_162 = value_162
                                                                _roots.scopes[-1].append(local_t2p_l949_8b2ab5495f_162)
                                                            with _roots.heap.statement_context:
                                                                value_164 = local_t2p_l948_6a49b6293e_155
                                                                value_165 = _Cell(value_164)
                                                                _stmt_stack[-1].append(value_165)
                                                                value_166 = local_t2p_l949_8b2ab5495f_162
                                                                value_167 = _Cell(value_166)
                                                                _stmt_stack[-1].append(value_167)
                                                                value_168 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_165, value_167)
                                                                _stmt_stack[-1].append(value_168)
                                                                local_t2p_l950_7de07bd2bf_168 = value_168
                                                                _roots.scopes[-1].append(local_t2p_l950_7de07bd2bf_168)
                                                            value_170 = local_t2p_l950_7de07bd2bf_168
                                                            value_171 = _Cell(value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = local_t2p_l948_6a49b6293e_155
                                                            value_173 = _Cell(value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = local_t2p_l949_8b2ab5495f_162
                                                            value_175 = _Cell(value_174)
                                                            _stmt_stack[-1].append(value_175)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_176 = "if ("
                                                                    value_177 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_176,))
                                                                    _stmt_stack[-1].append(value_177)
                                                                    value_178 = _Cell(value_177)
                                                                    _stmt_stack[-1].append(value_178)
                                                                    value_179 = local_t2p_l936_06c9f58fca_5.get()
                                                                    _stmt_stack[-1].append(value_179)
                                                                    value_180 = _Cell(value_179)
                                                                    _stmt_stack[-1].append(value_180)
                                                                    value_181 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_180)
                                                                    _stmt_stack[-1].append(value_181)
                                                                    value_182 = _Cell(value_181)
                                                                    _stmt_stack[-1].append(value_182)
                                                                    value_183 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_178, value_182)
                                                                    _stmt_stack[-1].append(value_183)
                                                                    value_184 = _Cell(value_183)
                                                                    _stmt_stack[-1].append(value_184)
                                                                    value_185 = " < 0n || "
                                                                    value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_185,))
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(value_186)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = local_t2p_l936_06c9f58fca_5.get()
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = " > 18446744073709551615n) return INVALID;"
                                                                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_187, value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_184, value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = _roots.keep(_Vector([value_200], 1))
                                                                    local_t2p_l951_11288e5c97_201 = _roots.bind(_Cell(value_201))
                                                                value_203 = _roots.keep(local_t2p_l951_11288e5c97_201)
                                                                value_204 = value_203
                                                            value_205 = _Cell(value_204)
                                                            _stmt_stack[-1].append(value_205)
                                                            value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_171, value_173, value_175, value_205)
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = value_206
                                                    with _roots.heap.statement_context:
                                                        value_208 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_653aeed2b2._empty_0
                                                        _stmt_stack[-1].append(value_208)
                                                        raise _Thrown("_exception_45c5d77ee01c96", value_208, True)
                                                else:
                                                    pass
                                        value_82()
                                    except _Thrown as value_81:
                                        if value_81.type_key == "_exception_45c5d77ee01c96":
                                            with _roots.heap.scope_context:
                                                local_t2p_l952_472874aa9d_208 = _roots.bind(_Cell(value_81.value))
                                        else:
                                            raise
                                except BaseException as value_81:
                                    value_80 = value_81
                                if not isinstance(value_80, (_Exit, _Abort)):
                                    try:
                                        with _Unwinding(state, value_80):
                                            pass
                                    except BaseException as value_81:
                                        value_80 = value_81
                                if value_80 is not None:
                                    raise value_80
                else:
                    pass
            _stmt_stack.append([])
            try:
                value_210 = local_t2p_l936_06c9f58fca_5.get()
                _stmt_stack[-1].append(value_210)
                raise _Return(value_210)
            except (_Return, _Thrown) as _stmt_error:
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
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_211)
                raise _Return(value_211)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a = False
def fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a(state, local_t2p_l953_200146000a_0, local_t2p_l954_f29885f9c6_1, local_t2p_l955_ed4038ec66_2, local_t2p_l956_b36f784e82_3, local_t2p_l957_c869e195b8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a, unit_978244ecfe9e, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_14cc7aec9a = True
    with state._heap.frame(state, (local_t2p_l953_200146000a_0, local_t2p_l954_f29885f9c6_1, local_t2p_l955_ed4038ec66_2, local_t2p_l956_b36f784e82_3, local_t2p_l957_c869e195b8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l956_b36f784e82_3.get()
                        local_t2p_l958_98f1915cd5_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l958_98f1915cd5_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l958_98f1915cd5_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "write"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l959_2bb5b029e5_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l959_2bb5b029e5_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l958_98f1915cd5_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l959_2bb5b029e5_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l960_822107ecc4_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l960_822107ecc4_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l960_822107ecc4_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l958_98f1915cd5_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l959_2bb5b029e5_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = "if (typeof "
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l957_c869e195b8_4.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = " !== \"symbol\") return INVALID;"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            _stmt_stack[-1].append(value_35)
                            value_36 = _Cell(value_35)
                            _stmt_stack[-1].append(value_36)
                            value_37 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _roots.keep(_Vector([value_40], 1))
                            local_t2p_l961_2d46d8b4ae_41 = _roots.bind(_Cell(value_41))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_43 = _roots.keep(local_t2p_l961_2d46d8b4ae_41)
                        value_44 = value_43
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = value_46
            except (_Return, _Thrown) as _stmt_error:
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
                value_48 = local_t2p_l957_c869e195b8_4.get()
                _roots.operands[0].append(value_48)
                return value_48
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            try:
                value_49 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_49)
                return value_49
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3(state, local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, local_t2p_l1387_105cce1737_2, local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3, unit_232313f05355, unit_27fa1200fdb8, unit_3d0c4d3b503e, unit_444b26dc5b65, unit_5f1acd6a945c, unit_8bbb157562b1, unit_978244ecfe9e, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_f27a6b9cd6f7, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_b as unit_f27a6b9cd6f7
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3 = True
    with state._heap.frame(state, (local_t2p_l1385_7ba36f6e3a_0, local_t2p_l1386_3afbee3b07_1, local_t2p_l1387_105cce1737_2, local_t2p_l1388_4c3a0f93fa_3, local_t2p_l1389_9c7da1fcaa_4, local_t2p_l1390_68d6b882e2_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            with _roots.heap.statement_context:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_7 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                                _stmt_stack[-1].append(value_7)
                                value_8 = _Cell(value_7)
                                _stmt_stack[-1].append(value_8)
                                value_9 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_8)
                                _stmt_stack[-1].append(value_9)
                                local_t2p_l1391_81777cf70c_9 = value_9
                                _roots.scopes[-1].append(local_t2p_l1391_81777cf70c_9)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_11 = local_t2p_l1391_81777cf70c_9
                                value_12 = _Cell(value_11)
                                _stmt_stack[-1].append(value_12)
                                value_13 = "sizeCaps"
                                value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_13,))
                                _stmt_stack[-1].append(value_14)
                                value_15 = _Cell(value_14)
                                _stmt_stack[-1].append(value_15)
                                value_16 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_12, value_15)
                                _stmt_stack[-1].append(value_16)
                                local_t2p_l1392_2607ed0ebc_16 = value_16
                                _roots.scopes[-1].append(local_t2p_l1392_2607ed0ebc_16)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_18 = local_t2p_l1391_81777cf70c_9
                                value_19 = _Cell(value_18)
                                _stmt_stack[-1].append(value_19)
                                value_20 = local_t2p_l1392_2607ed0ebc_16
                                value_21 = _Cell(value_20)
                                _stmt_stack[-1].append(value_21)
                                value_22 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_19, value_21)
                                _stmt_stack[-1].append(value_22)
                                local_t2p_l1393_f40d76a80a_22 = value_22
                                _roots.scopes[-1].append(local_t2p_l1393_f40d76a80a_22)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_24 = local_t2p_l1393_f40d76a80a_22
                            value_25 = _Cell(value_24)
                            _stmt_stack[-1].append(value_25)
                            value_26 = local_t2p_l1391_81777cf70c_9
                            value_27 = _Cell(value_26)
                            _stmt_stack[-1].append(value_27)
                            value_28 = local_t2p_l1392_2607ed0ebc_16
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_30 = local_t2p_l1389_9c7da1fcaa_4.get()
                                    _stmt_stack[-1].append(value_30)
                                    value_31 = _Cell(value_30)
                                    _stmt_stack[-1].append(value_31)
                                    value_32 = _Cell("_zod")
                                    _stmt_stack[-1].append(value_32)
                                    value_33 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_31, value_32)
                                    _stmt_stack[-1].append(value_33)
                                    value_34 = _Cell(value_33)
                                    _stmt_stack[-1].append(value_34)
                                    value_35 = _Cell("def")
                                    _stmt_stack[-1].append(value_35)
                                    value_36 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_34, value_35)
                                    _stmt_stack[-1].append(value_36)
                                    value_37 = _Cell(value_36)
                                    _stmt_stack[-1].append(value_37)
                                    value_38 = _Cell("checks")
                                    _stmt_stack[-1].append(value_38)
                                    value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                                    _stmt_stack[-1].append(value_39)
                                    value_40 = _Cell(value_39)
                                    _stmt_stack[-1].append(value_40)
                                    value_41 = _roots.keep(_Vector([value_40], 1))
                                    local_t2p_l1394_5457be2611_41 = _roots.bind(_Cell(value_41))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_43 = _roots.keep(local_t2p_l1394_5457be2611_41)
                                value_44 = value_43
                            value_45 = _Cell(value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_25, value_27, value_29, value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = value_46
                        value_48 = _Cell(value_47)
                        _stmt_stack[-1].append(value_48)
                        value_49 = unit_de618a50001c.fn_t2p_rt_core_ts_jsForOfStart_282654____0e673d8674(state, value_48)
                        _stmt_stack[-1].append(value_49)
                        local_t2p_l1395_1bd7a035ca_49 = _roots.bind(_Cell(value_49))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_51 = local_t2p_l1395_1bd7a035ca_49.get()
                        _stmt_stack[-1].append(value_51)
                        value_52 = _Cell(value_51)
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(0.0)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_52, value_53)
                        local_t2p_l1396_0bf571c5f2_54 = value_54
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = None
                        try:
                            try:
                                with _roots.heap.statement_context:
                                    while True:
                                        try:
                                            value_58 = local_t2p_l1396_0bf571c5f2_54
                                            value_59 = value_58 >= 0.0
                                            value_60 = value_59
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        if not value_60:
                                            break
                                        try:
                                            def value_61():
                                                nonlocal local_t2p_l1396_0bf571c5f2_54
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_62 = local_t2p_l1395_1bd7a035ca_49.get()
                                                        _stmt_stack[-1].append(value_62)
                                                        value_63 = _Cell(value_62)
                                                        _stmt_stack[-1].append(value_63)
                                                        value_64 = local_t2p_l1396_0bf571c5f2_54
                                                        value_65 = _Cell(value_64)
                                                        _stmt_stack[-1].append(value_65)
                                                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsForOfAt_287495____d78341d09b(state, value_63, value_65)
                                                        _stmt_stack[-1].append(value_66)
                                                        value_67 = _Cell(value_66)
                                                        _stmt_stack[-1].append(value_67)
                                                        value_68 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayOf_397482____28538d40eb(state, value_67)
                                                        _stmt_stack[-1].append(value_68)
                                                        local_t2p_l1397_5bbd5d7212_68 = _roots.bind(_Cell(value_68))
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l1398_3ea74f2555_69 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_71 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_73 = local_t2p_l1397_5bbd5d7212_68.get()
                                                                            _stmt_stack[-1].append(value_73)
                                                                            value_74 = _Cell(value_73)
                                                                            _stmt_stack[-1].append(value_74)
                                                                            value_75 = _Cell(0.0)
                                                                            _stmt_stack[-1].append(value_75)
                                                                            value_76 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_74, value_75)
                                                                            _stmt_stack[-1].append(value_76)
                                                                            value_77 = _Cell(value_76)
                                                                            _stmt_stack[-1].append(value_77)
                                                                            value_78 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsToNumberChecked_133246__efad6ed7f9(state, value_77)
                                                                            local_t2p_l1398_3ea74f2555_69.value = value_78
                                                                    except _Thrown as value_72:
                                                                        if value_72.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1399_366d1f1bdd_78 = _roots.bind(_Cell(value_72.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_80 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_82():
                                                                                                nonlocal local_t2p_l1396_0bf571c5f2_54
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_83 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_85 = local_t2p_l1397_5bbd5d7212_68.get()
                                                                                                                _stmt_stack[-1].append(value_85)
                                                                                                                value_86 = _Cell(value_85)
                                                                                                                _stmt_stack[-1].append(value_86)
                                                                                                                value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_86)
                                                                                                        except _Thrown as value_84:
                                                                                                            if value_84.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l1400_13202c67ed_87 = _roots.bind(_Cell(value_84.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_84:
                                                                                                        value_83 = value_84
                                                                                                    if not isinstance(value_83, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_83):
                                                                                                                pass
                                                                                                        except BaseException as value_84:
                                                                                                            value_83 = value_84
                                                                                                    if value_83 is not None:
                                                                                                        raise value_83
                                                                                            value_82()
                                                                                        except _Thrown as value_81:
                                                                                            if value_81.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1401_297f19986d_88 = _roots.bind(_Cell(value_81.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_81:
                                                                                        value_80 = value_81
                                                                                    if not isinstance(value_80, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_80):
                                                                                                pass
                                                                                        except BaseException as value_81:
                                                                                            value_80 = value_81
                                                                                    if value_80 is not None:
                                                                                        raise value_80
                                                                                with _roots.heap.statement_context:
                                                                                    value_90 = local_t2p_l1399_366d1f1bdd_78.get()
                                                                                    _stmt_stack[-1].append(value_90)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_90, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_72:
                                                                    value_71 = value_72
                                                                if not isinstance(value_71, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_71):
                                                                            pass
                                                                    except BaseException as value_72:
                                                                        value_71 = value_72
                                                                if value_71 is not None:
                                                                    raise value_71
                                                            value_91 = local_t2p_l1398_3ea74f2555_69.get()
                                                            value_92 = _roots.keep(value_91)
                                                        local_t2p_l1402_bacab908d2_92 = value_92
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                local_t2p_l1403_a9d081a42f_93 = _roots.bind(_Cell(None, False))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_95 = None
                                                                try:
                                                                    try:
                                                                        with _roots.heap.statement_context:
                                                                            value_97 = local_t2p_l1397_5bbd5d7212_68.get()
                                                                            _stmt_stack[-1].append(value_97)
                                                                            value_98 = _Cell(value_97)
                                                                            _stmt_stack[-1].append(value_98)
                                                                            value_99 = _Cell(1.0)
                                                                            _stmt_stack[-1].append(value_99)
                                                                            value_100 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsDestructureGet_398312___519dd5382c(state, value_98, value_99)
                                                                            _stmt_stack[-1].append(value_100)
                                                                            local_t2p_l1403_a9d081a42f_93.value = value_100
                                                                    except _Thrown as value_96:
                                                                        if value_96.type_key == "_exception_e18b50ad06c684":
                                                                            with _roots.heap.scope_context:
                                                                                local_t2p_l1404_188807efad_100 = _roots.bind(_Cell(value_96.value))
                                                                                with _roots.heap.statement_context:
                                                                                    value_102 = None
                                                                                    try:
                                                                                        try:
                                                                                            def value_104():
                                                                                                nonlocal local_t2p_l1396_0bf571c5f2_54, local_t2p_l1402_bacab908d2_92
                                                                                                with _roots.heap.statement_context:
                                                                                                    value_105 = None
                                                                                                    try:
                                                                                                        try:
                                                                                                            with _roots.heap.statement_context:
                                                                                                                value_107 = local_t2p_l1397_5bbd5d7212_68.get()
                                                                                                                _stmt_stack[-1].append(value_107)
                                                                                                                value_108 = _Cell(value_107)
                                                                                                                _stmt_stack[-1].append(value_108)
                                                                                                                value_109 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsDestructureClose_399571_2cfc2a0c8b(state, value_108)
                                                                                                        except _Thrown as value_106:
                                                                                                            if value_106.type_key == "_exception_e18b50ad06c684":
                                                                                                                with _roots.heap.scope_context:
                                                                                                                    local_t2p_l1405_b7bec9590d_109 = _roots.bind(_Cell(value_106.value))
                                                                                                            else:
                                                                                                                raise
                                                                                                    except BaseException as value_106:
                                                                                                        value_105 = value_106
                                                                                                    if not isinstance(value_105, (_Exit, _Abort)):
                                                                                                        try:
                                                                                                            with _Unwinding(state, value_105):
                                                                                                                pass
                                                                                                        except BaseException as value_106:
                                                                                                            value_105 = value_106
                                                                                                    if value_105 is not None:
                                                                                                        raise value_105
                                                                                            value_104()
                                                                                        except _Thrown as value_103:
                                                                                            if value_103.type_key == "_exception_e18b50ad06c684":
                                                                                                with _roots.heap.scope_context:
                                                                                                    local_t2p_l1406_76b3f97177_110 = _roots.bind(_Cell(value_103.value))
                                                                                            else:
                                                                                                raise
                                                                                    except BaseException as value_103:
                                                                                        value_102 = value_103
                                                                                    if not isinstance(value_102, (_Exit, _Abort)):
                                                                                        try:
                                                                                            with _Unwinding(state, value_102):
                                                                                                pass
                                                                                        except BaseException as value_103:
                                                                                            value_102 = value_103
                                                                                    if value_102 is not None:
                                                                                        raise value_102
                                                                                with _roots.heap.statement_context:
                                                                                    value_112 = local_t2p_l1404_188807efad_100.get()
                                                                                    _stmt_stack[-1].append(value_112)
                                                                                    raise _Thrown("_exception_e18b50ad06c684", value_112, True)
                                                                        else:
                                                                            raise
                                                                except BaseException as value_96:
                                                                    value_95 = value_96
                                                                if not isinstance(value_95, (_Exit, _Abort)):
                                                                    try:
                                                                        with _Unwinding(state, value_95):
                                                                            pass
                                                                    except BaseException as value_96:
                                                                        value_95 = value_96
                                                                if value_95 is not None:
                                                                    raise value_95
                                                            value_113 = local_t2p_l1403_a9d081a42f_93.get()
                                                            _stmt_stack[-1].append(value_113)
                                                            value_114 = value_113
                                                        local_t2p_l1407_8ae3dcc2cb_114 = value_114
                                                        _roots.scopes[-1].append(local_t2p_l1407_8ae3dcc2cb_114)
                                                    with _roots.heap.statement_context:
                                                        value_116 = local_t2p_l1397_5bbd5d7212_68.get()
                                                        _stmt_stack[-1].append(value_116)
                                                        value_117 = _Cell(value_116)
                                                        _stmt_stack[-1].append(value_117)
                                                        value_118 = _Cell(2.0)
                                                        _stmt_stack[-1].append(value_118)
                                                        value_119 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsDestructureFinish_39923_6ae9ec326d(state, value_117, value_118)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_120 = local_t2p_l1388_4c3a0f93fa_3.get()
                                                                local_t2p_l1408_9f7670c680_120 = value_120
                                                                _roots.scopes[-1].append(local_t2p_l1408_9f7670c680_120)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_122 = local_t2p_l1408_9f7670c680_120
                                                                value_123 = _Cell(value_122)
                                                                _stmt_stack[-1].append(value_123)
                                                                value_124 = "write"
                                                                value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                                                                _stmt_stack[-1].append(value_125)
                                                                value_126 = _Cell(value_125)
                                                                _stmt_stack[-1].append(value_126)
                                                                value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                                                                _stmt_stack[-1].append(value_127)
                                                                local_t2p_l1409_8ad94046d1_127 = value_127
                                                                _roots.scopes[-1].append(local_t2p_l1409_8ad94046d1_127)
                                                            with _roots.heap.statement_context:
                                                                value_129 = local_t2p_l1408_9f7670c680_120
                                                                value_130 = _Cell(value_129)
                                                                _stmt_stack[-1].append(value_130)
                                                                value_131 = local_t2p_l1409_8ad94046d1_127
                                                                value_132 = _Cell(value_131)
                                                                _stmt_stack[-1].append(value_132)
                                                                value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                                                                _stmt_stack[-1].append(value_133)
                                                                local_t2p_l1410_94bf5acd57_133 = value_133
                                                                _roots.scopes[-1].append(local_t2p_l1410_94bf5acd57_133)
                                                            value_135 = local_t2p_l1410_94bf5acd57_133
                                                            value_136 = _Cell(value_135)
                                                            _stmt_stack[-1].append(value_136)
                                                            value_137 = local_t2p_l1408_9f7670c680_120
                                                            value_138 = _Cell(value_137)
                                                            _stmt_stack[-1].append(value_138)
                                                            value_139 = local_t2p_l1409_8ad94046d1_127
                                                            value_140 = _Cell(value_139)
                                                            _stmt_stack[-1].append(value_140)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_141 = "if ("
                                                                    value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                                                                    _stmt_stack[-1].append(value_142)
                                                                    value_143 = _Cell(value_142)
                                                                    _stmt_stack[-1].append(value_143)
                                                                    value_144 = local_t2p_l1390_68d6b882e2_5.get()
                                                                    _stmt_stack[-1].append(value_144)
                                                                    value_145 = _Cell(value_144)
                                                                    _stmt_stack[-1].append(value_145)
                                                                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_145)
                                                                    _stmt_stack[-1].append(value_146)
                                                                    value_147 = _Cell(value_146)
                                                                    _stmt_stack[-1].append(value_147)
                                                                    value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_143, value_147)
                                                                    _stmt_stack[-1].append(value_148)
                                                                    value_149 = _Cell(value_148)
                                                                    _stmt_stack[-1].append(value_149)
                                                                    value_150 = " > "
                                                                    value_151 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_150,))
                                                                    _stmt_stack[-1].append(value_151)
                                                                    value_152 = _Cell(value_151)
                                                                    _stmt_stack[-1].append(value_152)
                                                                    value_153 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:18392")
                                                                    _stmt_stack[-1].append(value_153)
                                                                    value_154 = _Cell("numericOperand")
                                                                    _stmt_stack[-1].append(value_154)
                                                                    value_155 = _Cell(2.0)
                                                                    _stmt_stack[-1].append(value_155)
                                                                    value_156 = _Cell("function numericOperand(value, label) {\n    if (typeof value !== \"number\" || !Number.isFinite(value)) {\n        throw new ZodCompileUnsupportedError(`${label} bound of type ${typeof value}`);\n    }\n    return `${value}`;\n}")
                                                                    _stmt_stack[-1].append(value_156)
                                                                    value_157 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_157)
                                                                    value_158 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_158)
                                                                    def value_159():
                                                                        def invoke(argument0, argument1, argument2, argument3):
                                                                            return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                        def clone():
                                                                            return value_159()
                                                                        return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_36ccff0656), (state, ))
                                                                    value_160 = _roots.keep(value_159())
                                                                    value_161 = _Cell(value_160)
                                                                    _stmt_stack[-1].append(value_161)
                                                                    value_162 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_153, value_154, value_155, value_156, value_157, value_158, value_161)
                                                                    _stmt_stack[-1].append(value_162)
                                                                    value_163 = _Cell(value_162)
                                                                    _stmt_stack[-1].append(value_163)
                                                                    value_164 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                                    _stmt_stack[-1].append(value_164)
                                                                    value_165 = _Cell(value_164)
                                                                    _stmt_stack[-1].append(value_165)
                                                                    with _roots.heap.scope_context:
                                                                        with _roots.heap.statement_context:
                                                                            value_166 = local_t2p_l1402_bacab908d2_92
                                                                            value_167 = value_166
                                                                            value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_167,))
                                                                            _stmt_stack[-1].append(value_168)
                                                                            value_169 = _Cell(value_168)
                                                                            _stmt_stack[-1].append(value_169)
                                                                            value_170 = local_t2p_l1407_8ae3dcc2cb_114
                                                                            value_171 = _Cell(value_170)
                                                                            _stmt_stack[-1].append(value_171)
                                                                            value_172 = _Cell("_zod")
                                                                            _stmt_stack[-1].append(value_172)
                                                                            value_173 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_171, value_172)
                                                                            _stmt_stack[-1].append(value_173)
                                                                            value_174 = _Cell(value_173)
                                                                            _stmt_stack[-1].append(value_174)
                                                                            value_175 = _Cell("def")
                                                                            _stmt_stack[-1].append(value_175)
                                                                            value_176 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_174, value_175)
                                                                            _stmt_stack[-1].append(value_176)
                                                                            value_177 = _Cell(value_176)
                                                                            _stmt_stack[-1].append(value_177)
                                                                            value_178 = _Cell("check")
                                                                            _stmt_stack[-1].append(value_178)
                                                                            value_179 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_177, value_178)
                                                                            _stmt_stack[-1].append(value_179)
                                                                            value_180 = _Cell(value_179)
                                                                            _stmt_stack[-1].append(value_180)
                                                                            value_181 = _roots.keep(_Vector([value_169, value_180], 2))
                                                                            local_t2p_l1411_4909ad9f3c_181 = _roots.bind(_Cell(value_181))
                                                                        value_183 = _roots.keep(local_t2p_l1411_4909ad9f3c_181)
                                                                        value_184 = value_183
                                                                    value_185 = _Cell(value_184)
                                                                    _stmt_stack[-1].append(value_185)
                                                                    value_186 = _Cell("numericOperand")
                                                                    _stmt_stack[-1].append(value_186)
                                                                    value_187 = _Cell(True)
                                                                    _stmt_stack[-1].append(value_187)
                                                                    value_188 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_163, value_165, value_185, value_186, value_187)
                                                                    _stmt_stack[-1].append(value_188)
                                                                    value_189 = _Cell(value_188)
                                                                    _stmt_stack[-1].append(value_189)
                                                                    value_190 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_189)
                                                                    _stmt_stack[-1].append(value_190)
                                                                    value_191 = _Cell(value_190)
                                                                    _stmt_stack[-1].append(value_191)
                                                                    value_192 = ") return INVALID;"
                                                                    value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                                                    _stmt_stack[-1].append(value_193)
                                                                    value_194 = _Cell(value_193)
                                                                    _stmt_stack[-1].append(value_194)
                                                                    value_195 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_191, value_194)
                                                                    _stmt_stack[-1].append(value_195)
                                                                    value_196 = _Cell(value_195)
                                                                    _stmt_stack[-1].append(value_196)
                                                                    value_197 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_152, value_196)
                                                                    _stmt_stack[-1].append(value_197)
                                                                    value_198 = _Cell(value_197)
                                                                    _stmt_stack[-1].append(value_198)
                                                                    value_199 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_149, value_198)
                                                                    _stmt_stack[-1].append(value_199)
                                                                    value_200 = _Cell(value_199)
                                                                    _stmt_stack[-1].append(value_200)
                                                                    value_201 = _roots.keep(_Vector([value_200], 1))
                                                                    local_t2p_l1412_ae748a23bd_201 = _roots.bind(_Cell(value_201))
                                                                value_203 = _roots.keep(local_t2p_l1412_ae748a23bd_201)
                                                                value_204 = value_203
                                                            value_205 = _Cell(value_204)
                                                            _stmt_stack[-1].append(value_205)
                                                            value_206 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_205)
                                                            _stmt_stack[-1].append(value_206)
                                                            value_207 = value_206
                                            value_61()
                                        except _Continue:
                                            pass
                                        except _Break:
                                            break
                                        try:
                                            def value_208():
                                                nonlocal local_t2p_l1396_0bf571c5f2_54
                                                _stmt_stack.append([])
                                                try:
                                                    value_209 = local_t2p_l1395_1bd7a035ca_49.get()
                                                    _stmt_stack[-1].append(value_209)
                                                    value_210 = _Cell(value_209)
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = local_t2p_l1396_0bf571c5f2_54
                                                    value_212 = value_211 + 1.0
                                                    value_213 = _Cell(value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsForOfNext_285968____797d5c4ddc(state, value_210, value_213)
                                                    local_t2p_l1396_0bf571c5f2_54 = value_214
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                            value_208()
                                        except _Continue:
                                            continue
                                        except _Break:
                                            break
                            except _Thrown as value_57:
                                if value_57.type_key == "_exception_e18b50ad06c684":
                                    with _roots.heap.scope_context:
                                        local_t2p_l1413_db7f8324f5_214 = _roots.bind(_Cell(value_57.value))
                                        with _roots.heap.statement_context:
                                            value_216 = None
                                            try:
                                                try:
                                                    def value_218():
                                                        nonlocal local_t2p_l1396_0bf571c5f2_54
                                                        with _roots.heap.statement_context:
                                                            value_219 = local_t2p_l1395_1bd7a035ca_49.get()
                                                            _stmt_stack[-1].append(value_219)
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_220)
                                                    value_218()
                                                except _Thrown as value_217:
                                                    if value_217.type_key == "_exception_e18b50ad06c684":
                                                        with _roots.heap.scope_context:
                                                            local_t2p_l1414_bb53569d08_221 = _roots.bind(_Cell(value_217.value))
                                                    else:
                                                        raise
                                            except BaseException as value_217:
                                                value_216 = value_217
                                            if not isinstance(value_216, (_Exit, _Abort)):
                                                try:
                                                    with _Unwinding(state, value_216):
                                                        pass
                                                except BaseException as value_217:
                                                    value_216 = value_217
                                            if value_216 is not None:
                                                raise value_216
                                        _stmt_stack.append([])
                                        try:
                                            value_223 = local_t2p_l1413_db7f8324f5_214.get()
                                            _stmt_stack[-1].append(value_223)
                                            raise _Thrown("_exception_e18b50ad06c684", value_223, True)
                                        except (_Return, _Thrown) as _stmt_error:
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
                        except BaseException as value_57:
                            value_56 = value_57
                        if not isinstance(value_56, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_56):
                                    _stmt_stack.append([])
                                    try:
                                        value_224 = local_t2p_l1395_1bd7a035ca_49.get()
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _Cell(value_224)
                                        _stmt_stack[-1].append(value_225)
                                        value_226 = unit_f27a6b9cd6f7.fn_t2p_rt_core_ts_jsForOfClose_285116____88fcd48c70(state, value_225)
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                            except BaseException as value_57:
                                value_56 = value_57
                        if value_56 is not None:
                            raise value_56
            _stmt_stack.append([])
            try:
                value_227 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_227)
                raise _Return(value_227)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975(state, local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, local_t2p_l1419_3bca362783_4, local_t2p_l1420_5cc24457d0_5, local_t2p_l1421_7a7f85c6ff_6, local_t2p_l1422_0c1ef68a4a_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975, unit_232313f05355, unit_4d89f1d7a209, unit_67ea2f6cc884, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e7f23f4975 = True
    with state._heap.frame(state, (local_t2p_l1415_7f79b0c548_0, local_t2p_l1416_b1b9360b0e_1, local_t2p_l1417_99a0287a9e_2, local_t2p_l1418_902e7ed3e9_3, local_t2p_l1419_3bca362783_4, local_t2p_l1420_5cc24457d0_5, local_t2p_l1421_7a7f85c6ff_6, local_t2p_l1422_0c1ef68a4a_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l1422_0c1ef68a4a_7.get()
                        local_t2p_l1423_b61c97da51_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l1423_b61c97da51_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l1423_b61c97da51_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l1423_b61c97da51_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l1424_668479c746_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1424_668479c746_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("def")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1425_1dcc05f7da_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1425_1dcc05f7da_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("outputVar")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1426_ff7fc8d328_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1426_ff7fc8d328_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("iVar")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1427_6d872f23b1_30 = value_30
                _roots.scopes[-1].append(local_t2p_l1427_6d872f23b1_30)
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = _Cell("elemVar")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(False)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l1428_22cf8ad1d7_34 = value_34
                _roots.scopes[-1].append(local_t2p_l1428_22cf8ad1d7_34)
            except (_Return, _Thrown) as _stmt_error:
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
                value_36 = local_t2p_l1425_1dcc05f7da_22
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l1420_5cc24457d0_5.get()
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell(value_38)
                _stmt_stack[-1].append(value_39)
                value_40 = _Cell("_zod")
                _stmt_stack[-1].append(value_40)
                value_41 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_39, value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = _Cell("def")
                _stmt_stack[-1].append(value_43)
                value_44 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_42, value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_37, value_45)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_47 = local_t2p_l1418_902e7ed3e9_3.get()
                        local_t2p_l1429_2adeb15a29_47 = value_47
                        _roots.scopes[-1].append(local_t2p_l1429_2adeb15a29_47)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_49 = local_t2p_l1429_2adeb15a29_47
                        value_50 = _Cell(value_49)
                        _stmt_stack[-1].append(value_50)
                        value_51 = "write"
                        value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                        _stmt_stack[-1].append(value_52)
                        value_53 = _Cell(value_52)
                        _stmt_stack[-1].append(value_53)
                        value_54 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_50, value_53)
                        _stmt_stack[-1].append(value_54)
                        local_t2p_l1430_1111e09a5c_54 = value_54
                        _roots.scopes[-1].append(local_t2p_l1430_1111e09a5c_54)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_56 = local_t2p_l1429_2adeb15a29_47
                        value_57 = _Cell(value_56)
                        _stmt_stack[-1].append(value_57)
                        value_58 = local_t2p_l1430_1111e09a5c_54
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_57, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l1431_9c67c33386_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l1431_9c67c33386_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_62 = local_t2p_l1431_9c67c33386_60
                    value_63 = _Cell(value_62)
                    _stmt_stack[-1].append(value_63)
                    value_64 = local_t2p_l1429_2adeb15a29_47
                    value_65 = _Cell(value_64)
                    _stmt_stack[-1].append(value_65)
                    value_66 = local_t2p_l1430_1111e09a5c_54
                    value_67 = _Cell(value_66)
                    _stmt_stack[-1].append(value_67)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_68 = "if (!Array.isArray("
                            value_69 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_68,))
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = local_t2p_l1421_7a7f85c6ff_6.get()
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = ")) return INVALID;"
                            value_76 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_75,))
                            _stmt_stack[-1].append(value_76)
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_74, value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_70, value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _roots.keep(_Vector([value_81], 1))
                            local_t2p_l1432_f66f0d12da_82 = _roots.bind(_Cell(value_82))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_84 = _roots.keep(local_t2p_l1432_f66f0d12da_82)
                        value_85 = value_84
                    value_86 = _Cell(value_85)
                    _stmt_stack[-1].append(value_86)
                    value_87 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_63, value_65, value_67, value_86)
                    _stmt_stack[-1].append(value_87)
                    value_88 = value_87
            except (_Return, _Thrown) as _stmt_error:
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
                value_89 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57091")
                _stmt_stack[-1].append(value_89)
                value_90 = _Cell("generateSizeGate")
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(3.0)
                _stmt_stack[-1].append(value_91)
                value_92 = _Cell("function generateSizeGate(doc, schema, size) {\n    for (const [max, check] of util.sizeCaps(schema._zod.def.checks)) {\n        doc.write(`if (${size} > ${numericOperand(max, check._zod.def.check)}) return INVALID;`);\n    }\n}")
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(True)
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(True)
                _stmt_stack[-1].append(value_94)
                def value_95():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_95()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_142463df74), (state, ))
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
                        value_102 = local_t2p_l1418_902e7ed3e9_3.get()
                        _stmt_stack[-1].append(value_102)
                        value_103 = _Cell(value_102)
                        _stmt_stack[-1].append(value_103)
                        value_104 = local_t2p_l1420_5cc24457d0_5.get()
                        _stmt_stack[-1].append(value_104)
                        value_105 = _Cell(value_104)
                        _stmt_stack[-1].append(value_105)
                        value_106 = ""
                        value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                        _stmt_stack[-1].append(value_107)
                        value_108 = _Cell(value_107)
                        _stmt_stack[-1].append(value_108)
                        value_109 = local_t2p_l1421_7a7f85c6ff_6.get()
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_110)
                        _stmt_stack[-1].append(value_111)
                        value_112 = _Cell(value_111)
                        _stmt_stack[-1].append(value_112)
                        value_113 = ".length"
                        value_114 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_113,))
                        _stmt_stack[-1].append(value_114)
                        value_115 = _Cell(value_114)
                        _stmt_stack[-1].append(value_115)
                        value_116 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_112, value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = _Cell(value_116)
                        _stmt_stack[-1].append(value_117)
                        value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_108, value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = _Cell(value_118)
                        _stmt_stack[-1].append(value_119)
                        value_120 = _roots.keep(_Vector([value_103, value_105, value_119], 3))
                        local_t2p_l1433_0edc1c16a8_120 = _roots.bind(_Cell(value_120))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_122 = _roots.keep(local_t2p_l1433_0edc1c16a8_120)
                    value_123 = value_122
                value_124 = _Cell(value_123)
                _stmt_stack[-1].append(value_124)
                value_125 = _Cell("generateSizeGate")
                _stmt_stack[-1].append(value_125)
                value_126 = _Cell(True)
                _stmt_stack[-1].append(value_126)
                value_127 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_99, value_101, value_124, value_125, value_126)
                _stmt_stack[-1].append(value_127)
            except (_Return, _Thrown) as _stmt_error:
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
                value_128 = local_t2p_l1426_ff7fc8d328_26
                value_129 = _Cell(value_128)
                _stmt_stack[-1].append(value_129)
                value_130 = local_t2p_l1424_668479c746_18
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_131)
                if value_132:
                    value_134 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                    _stmt_stack[-1].append(value_134)
                    value_135 = _Cell("newVar")
                    _stmt_stack[-1].append(value_135)
                    value_136 = _Cell(1.0)
                    _stmt_stack[-1].append(value_136)
                    value_137 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                    _stmt_stack[-1].append(value_137)
                    value_138 = _Cell(True)
                    _stmt_stack[-1].append(value_138)
                    value_139 = _Cell(True)
                    _stmt_stack[-1].append(value_139)
                    def value_140():
                        def invoke(argument0, argument1, argument2, argument3):
                            return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                        def clone():
                            return value_140()
                        return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                    value_141 = _roots.keep(value_140())
                    value_142 = _Cell(value_141)
                    _stmt_stack[-1].append(value_142)
                    value_143 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_134, value_135, value_136, value_137, value_138, value_139, value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = _Cell(value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_145)
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    with _roots.heap.scope_context:
                        try:
                            value_147 = local_t2p_l1419_3bca362783_4.get()
                            value_148 = _Cell(value_147)
                            value_149 = _Vector([value_148], 1)
                            local_t2p_l1434_1598aff987_149 = _roots.bind(_Cell(value_149))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_151 = _roots.keep(local_t2p_l1434_1598aff987_149)
                        value_152 = value_151
                    value_153 = _Cell(value_152)
                    _stmt_stack[-1].append(value_153)
                    value_154 = _Cell("newVar")
                    _stmt_stack[-1].append(value_154)
                    value_155 = _Cell(True)
                    _stmt_stack[-1].append(value_155)
                    value_156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_144, value_146, value_153, value_154, value_155)
                    _stmt_stack[-1].append(value_156)
                    value_133 = value_156
                else:
                    value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                    _stmt_stack[-1].append(value_157)
                    value_133 = value_157
                value_158 = _Cell(value_133)
                _stmt_stack[-1].append(value_158)
                value_159 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_129, value_158)
            except (_Return, _Thrown) as _stmt_error:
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
                value_160 = local_t2p_l1427_6d872f23b1_30
                value_161 = _Cell(value_160)
                _stmt_stack[-1].append(value_161)
                value_162 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_162)
                value_163 = _Cell("newVar")
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell(1.0)
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_165)
                value_166 = _Cell(True)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(True)
                _stmt_stack[-1].append(value_167)
                def value_168():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_168()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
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
                    try:
                        value_175 = local_t2p_l1419_3bca362783_4.get()
                        value_176 = _Cell(value_175)
                        value_177 = _Vector([value_176], 1)
                        local_t2p_l1435_bc94475ec9_177 = _roots.bind(_Cell(value_177))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_179 = _roots.keep(local_t2p_l1435_bc94475ec9_177)
                    value_180 = value_179
                value_181 = _Cell(value_180)
                _stmt_stack[-1].append(value_181)
                value_182 = _Cell("newVar")
                _stmt_stack[-1].append(value_182)
                value_183 = _Cell(True)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_172, value_174, value_181, value_182, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_161, value_185)
            except (_Return, _Thrown) as _stmt_error:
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
                value_187 = local_t2p_l1428_22cf8ad1d7_34
                value_188 = _Cell(value_187)
                _stmt_stack[-1].append(value_188)
                value_189 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_189)
                value_190 = _Cell("newVar")
                _stmt_stack[-1].append(value_190)
                value_191 = _Cell(1.0)
                _stmt_stack[-1].append(value_191)
                value_192 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_192)
                value_193 = _Cell(True)
                _stmt_stack[-1].append(value_193)
                value_194 = _Cell(True)
                _stmt_stack[-1].append(value_194)
                def value_195():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_195()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_196 = _roots.keep(value_195())
                value_197 = _Cell(value_196)
                _stmt_stack[-1].append(value_197)
                value_198 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_189, value_190, value_191, value_192, value_193, value_194, value_197)
                _stmt_stack[-1].append(value_198)
                value_199 = _Cell(value_198)
                _stmt_stack[-1].append(value_199)
                value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_200)
                value_201 = _Cell(value_200)
                _stmt_stack[-1].append(value_201)
                with _roots.heap.scope_context:
                    try:
                        value_202 = local_t2p_l1419_3bca362783_4.get()
                        value_203 = _Cell(value_202)
                        value_204 = _Vector([value_203], 1)
                        local_t2p_l1436_130cf73c22_204 = _roots.bind(_Cell(value_204))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_206 = _roots.keep(local_t2p_l1436_130cf73c22_204)
                    value_207 = value_206
                value_208 = _Cell(value_207)
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell("newVar")
                _stmt_stack[-1].append(value_209)
                value_210 = _Cell(True)
                _stmt_stack[-1].append(value_210)
                value_211 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_199, value_201, value_208, value_209, value_210)
                _stmt_stack[-1].append(value_211)
                value_212 = _Cell(value_211)
                _stmt_stack[-1].append(value_212)
                value_213 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_188, value_212)
            except (_Return, _Thrown) as _stmt_error:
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
                value_214 = local_t2p_l1426_ff7fc8d328_26
                value_215 = _Cell(value_214)
                _stmt_stack[-1].append(value_215)
                value_216 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_215)
                _stmt_stack[-1].append(value_216)
                value_217 = _Cell(value_216)
                _stmt_stack[-1].append(value_217)
                value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_217)
                if value_218:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_219 = local_t2p_l1418_902e7ed3e9_3.get()
                                local_t2p_l1437_9a268fad33_219 = value_219
                                _roots.scopes[-1].append(local_t2p_l1437_9a268fad33_219)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_221 = local_t2p_l1437_9a268fad33_219
                                value_222 = _Cell(value_221)
                                _stmt_stack[-1].append(value_222)
                                value_223 = "write"
                                value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                _stmt_stack[-1].append(value_224)
                                value_225 = _Cell(value_224)
                                _stmt_stack[-1].append(value_225)
                                value_226 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_222, value_225)
                                _stmt_stack[-1].append(value_226)
                                local_t2p_l1438_abc0c0ef06_226 = value_226
                                _roots.scopes[-1].append(local_t2p_l1438_abc0c0ef06_226)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_228 = local_t2p_l1437_9a268fad33_219
                                value_229 = _Cell(value_228)
                                _stmt_stack[-1].append(value_229)
                                value_230 = local_t2p_l1438_abc0c0ef06_226
                                value_231 = _Cell(value_230)
                                _stmt_stack[-1].append(value_231)
                                value_232 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_229, value_231)
                                _stmt_stack[-1].append(value_232)
                                local_t2p_l1439_1cd52adf1f_232 = value_232
                                _roots.scopes[-1].append(local_t2p_l1439_1cd52adf1f_232)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_234 = local_t2p_l1439_1cd52adf1f_232
                            value_235 = _Cell(value_234)
                            _stmt_stack[-1].append(value_235)
                            value_236 = local_t2p_l1437_9a268fad33_219
                            value_237 = _Cell(value_236)
                            _stmt_stack[-1].append(value_237)
                            value_238 = local_t2p_l1438_abc0c0ef06_226
                            value_239 = _Cell(value_238)
                            _stmt_stack[-1].append(value_239)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_240 = "const "
                                    value_241 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_240,))
                                    _stmt_stack[-1].append(value_241)
                                    value_242 = _Cell(value_241)
                                    _stmt_stack[-1].append(value_242)
                                    value_243 = local_t2p_l1426_ff7fc8d328_26
                                    value_244 = _Cell(value_243)
                                    _stmt_stack[-1].append(value_244)
                                    value_245 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_244)
                                    _stmt_stack[-1].append(value_245)
                                    value_246 = _Cell(value_245)
                                    _stmt_stack[-1].append(value_246)
                                    value_247 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_246)
                                    _stmt_stack[-1].append(value_247)
                                    value_248 = _Cell(value_247)
                                    _stmt_stack[-1].append(value_248)
                                    value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_242, value_248)
                                    _stmt_stack[-1].append(value_249)
                                    value_250 = _Cell(value_249)
                                    _stmt_stack[-1].append(value_250)
                                    value_251 = " = new Array("
                                    value_252 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_251,))
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = _Cell(value_252)
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = local_t2p_l1421_7a7f85c6ff_6.get()
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = _Cell(value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = _Cell(value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = ".length);"
                                    value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                    _stmt_stack[-1].append(value_259)
                                    value_260 = _Cell(value_259)
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_257, value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = _Cell(value_261)
                                    _stmt_stack[-1].append(value_262)
                                    value_263 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_253, value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = _Cell(value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_250, value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = _Cell(value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _roots.keep(_Vector([value_266], 1))
                                    local_t2p_l1440_c582685831_267 = _roots.bind(_Cell(value_267))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_269 = _roots.keep(local_t2p_l1440_c582685831_267)
                                value_270 = value_269
                            value_271 = _Cell(value_270)
                            _stmt_stack[-1].append(value_271)
                            value_272 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_235, value_237, value_239, value_271)
                            _stmt_stack[-1].append(value_272)
                            value_273 = value_272
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_274 = local_t2p_l1418_902e7ed3e9_3.get()
                        local_t2p_l1441_1104785d51_274 = value_274
                        _roots.scopes[-1].append(local_t2p_l1441_1104785d51_274)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_276 = local_t2p_l1441_1104785d51_274
                        value_277 = _Cell(value_276)
                        _stmt_stack[-1].append(value_277)
                        value_278 = "write"
                        value_279 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_278,))
                        _stmt_stack[-1].append(value_279)
                        value_280 = _Cell(value_279)
                        _stmt_stack[-1].append(value_280)
                        value_281 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_277, value_280)
                        _stmt_stack[-1].append(value_281)
                        local_t2p_l1442_929abd217e_281 = value_281
                        _roots.scopes[-1].append(local_t2p_l1442_929abd217e_281)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_283 = local_t2p_l1441_1104785d51_274
                        value_284 = _Cell(value_283)
                        _stmt_stack[-1].append(value_284)
                        value_285 = local_t2p_l1442_929abd217e_281
                        value_286 = _Cell(value_285)
                        _stmt_stack[-1].append(value_286)
                        value_287 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_284, value_286)
                        _stmt_stack[-1].append(value_287)
                        local_t2p_l1443_15e02f24ea_287 = value_287
                        _roots.scopes[-1].append(local_t2p_l1443_15e02f24ea_287)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_289 = local_t2p_l1443_15e02f24ea_287
                    value_290 = _Cell(value_289)
                    _stmt_stack[-1].append(value_290)
                    value_291 = local_t2p_l1441_1104785d51_274
                    value_292 = _Cell(value_291)
                    _stmt_stack[-1].append(value_292)
                    value_293 = local_t2p_l1442_929abd217e_281
                    value_294 = _Cell(value_293)
                    _stmt_stack[-1].append(value_294)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_295 = "for (let "
                            value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                            _stmt_stack[-1].append(value_296)
                            value_297 = _Cell(value_296)
                            _stmt_stack[-1].append(value_297)
                            value_298 = local_t2p_l1427_6d872f23b1_30
                            value_299 = _Cell(value_298)
                            _stmt_stack[-1].append(value_299)
                            value_300 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_299)
                            _stmt_stack[-1].append(value_300)
                            value_301 = _Cell(value_300)
                            _stmt_stack[-1].append(value_301)
                            value_302 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_301)
                            _stmt_stack[-1].append(value_302)
                            value_303 = _Cell(value_302)
                            _stmt_stack[-1].append(value_303)
                            value_304 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_297, value_303)
                            _stmt_stack[-1].append(value_304)
                            value_305 = _Cell(value_304)
                            _stmt_stack[-1].append(value_305)
                            value_306 = " = 0; "
                            value_307 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_306,))
                            _stmt_stack[-1].append(value_307)
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = local_t2p_l1427_6d872f23b1_30
                            value_310 = _Cell(value_309)
                            _stmt_stack[-1].append(value_310)
                            value_311 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_310)
                            _stmt_stack[-1].append(value_311)
                            value_312 = _Cell(value_311)
                            _stmt_stack[-1].append(value_312)
                            value_313 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_312)
                            _stmt_stack[-1].append(value_313)
                            value_314 = _Cell(value_313)
                            _stmt_stack[-1].append(value_314)
                            value_315 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_308, value_314)
                            _stmt_stack[-1].append(value_315)
                            value_316 = _Cell(value_315)
                            _stmt_stack[-1].append(value_316)
                            value_317 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_305, value_316)
                            _stmt_stack[-1].append(value_317)
                            value_318 = _Cell(value_317)
                            _stmt_stack[-1].append(value_318)
                            value_319 = " < "
                            value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                            _stmt_stack[-1].append(value_320)
                            value_321 = _Cell(value_320)
                            _stmt_stack[-1].append(value_321)
                            value_322 = local_t2p_l1421_7a7f85c6ff_6.get()
                            _stmt_stack[-1].append(value_322)
                            value_323 = _Cell(value_322)
                            _stmt_stack[-1].append(value_323)
                            value_324 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_323)
                            _stmt_stack[-1].append(value_324)
                            value_325 = _Cell(value_324)
                            _stmt_stack[-1].append(value_325)
                            value_326 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_321, value_325)
                            _stmt_stack[-1].append(value_326)
                            value_327 = _Cell(value_326)
                            _stmt_stack[-1].append(value_327)
                            value_328 = ".length; "
                            value_329 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_328,))
                            _stmt_stack[-1].append(value_329)
                            value_330 = _Cell(value_329)
                            _stmt_stack[-1].append(value_330)
                            value_331 = local_t2p_l1427_6d872f23b1_30
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_334)
                            _stmt_stack[-1].append(value_335)
                            value_336 = _Cell(value_335)
                            _stmt_stack[-1].append(value_336)
                            value_337 = "++) {"
                            value_338 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_337,))
                            _stmt_stack[-1].append(value_338)
                            value_339 = _Cell(value_338)
                            _stmt_stack[-1].append(value_339)
                            value_340 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_336, value_339)
                            _stmt_stack[-1].append(value_340)
                            value_341 = _Cell(value_340)
                            _stmt_stack[-1].append(value_341)
                            value_342 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_330, value_341)
                            _stmt_stack[-1].append(value_342)
                            value_343 = _Cell(value_342)
                            _stmt_stack[-1].append(value_343)
                            value_344 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_327, value_343)
                            _stmt_stack[-1].append(value_344)
                            value_345 = _Cell(value_344)
                            _stmt_stack[-1].append(value_345)
                            value_346 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_318, value_345)
                            _stmt_stack[-1].append(value_346)
                            value_347 = _Cell(value_346)
                            _stmt_stack[-1].append(value_347)
                            value_348 = _roots.keep(_Vector([value_347], 1))
                            local_t2p_l1444_54e75e0d24_348 = _roots.bind(_Cell(value_348))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_350 = _roots.keep(local_t2p_l1444_54e75e0d24_348)
                        value_351 = value_350
                    value_352 = _Cell(value_351)
                    _stmt_stack[-1].append(value_352)
                    value_353 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_290, value_292, value_294, value_352)
                    _stmt_stack[-1].append(value_353)
                    value_354 = value_353
            except (_Return, _Thrown) as _stmt_error:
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
                        value_355 = local_t2p_l1418_902e7ed3e9_3.get()
                        local_t2p_l1445_e3624a5e63_355 = value_355
                        _roots.scopes[-1].append(local_t2p_l1445_e3624a5e63_355)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_357 = local_t2p_l1445_e3624a5e63_355
                        value_358 = _Cell(value_357)
                        _stmt_stack[-1].append(value_358)
                        value_359 = "indented"
                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                        _stmt_stack[-1].append(value_360)
                        value_361 = _Cell(value_360)
                        _stmt_stack[-1].append(value_361)
                        value_362 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_358, value_361)
                        _stmt_stack[-1].append(value_362)
                        local_t2p_l1446_00fdbe6111_362 = value_362
                        _roots.scopes[-1].append(local_t2p_l1446_00fdbe6111_362)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_364 = local_t2p_l1445_e3624a5e63_355
                        value_365 = _Cell(value_364)
                        _stmt_stack[-1].append(value_365)
                        value_366 = local_t2p_l1446_00fdbe6111_362
                        value_367 = _Cell(value_366)
                        _stmt_stack[-1].append(value_367)
                        value_368 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_365, value_367)
                        _stmt_stack[-1].append(value_368)
                        local_t2p_l1447_d40dc0db3a_368 = value_368
                        _roots.scopes[-1].append(local_t2p_l1447_d40dc0db3a_368)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_370 = local_t2p_l1447_d40dc0db3a_368
                    value_371 = _Cell(value_370)
                    _stmt_stack[-1].append(value_371)
                    value_372 = local_t2p_l1445_e3624a5e63_355
                    value_373 = _Cell(value_372)
                    _stmt_stack[-1].append(value_373)
                    value_374 = local_t2p_l1446_00fdbe6111_362
                    value_375 = _Cell(value_374)
                    _stmt_stack[-1].append(value_375)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_376 = _Cell("")
                            _stmt_stack[-1].append(value_376)
                            value_377 = _Cell(1.0)
                            _stmt_stack[-1].append(value_377)
                            value_378 = _Cell("(d) => {\n        d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n        const elemOutput = compileChild(d, ctx, def.element, elemVar, buildsValue);\n        if (outputVar && elemOutput !== null)\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n    }")
                            _stmt_stack[-1].append(value_378)
                            value_379 = _Cell(False)
                            _stmt_stack[-1].append(value_379)
                            value_380 = _Cell(True)
                            _stmt_stack[-1].append(value_380)
                            value_381 = local_t2p_l1419_3bca362783_4.get()
                            _stmt_stack[-1].append(value_381)
                            value_382 = _Cell(value_381)
                            _stmt_stack[-1].append(value_382)
                            value_383 = local_t2p_l1421_7a7f85c6ff_6.get()
                            _stmt_stack[-1].append(value_383)
                            value_384 = _Cell(value_383)
                            _stmt_stack[-1].append(value_384)
                            value_385 = local_t2p_l1424_668479c746_18
                            value_386 = _Cell(value_385)
                            _stmt_stack[-1].append(value_386)
                            value_387 = local_t2p_l1425_1dcc05f7da_22
                            value_388 = _Cell(value_387)
                            _stmt_stack[-1].append(value_388)
                            value_389 = local_t2p_l1426_ff7fc8d328_26
                            value_390 = _Cell(value_389)
                            _stmt_stack[-1].append(value_390)
                            value_391 = local_t2p_l1427_6d872f23b1_30
                            value_392 = _Cell(value_391)
                            _stmt_stack[-1].append(value_392)
                            value_393 = local_t2p_l1428_22cf8ad1d7_34
                            value_394 = _Cell(value_393)
                            _stmt_stack[-1].append(value_394)
                            def value_395(capture0, capture1, capture2, capture3, capture4, capture5, capture6):
                                def invoke(argument7, argument8, argument9, argument10):
                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef(state, capture0, capture1, capture2, capture3, capture4, capture5, capture6, _Cell(argument7), _Cell(argument8), _Cell(argument9), _Cell(argument10))
                                def clone():
                                    value_396 = capture0.get()
                                    value_397 = _storage._copy_e18b50ad06c684(value_396, True)
                                    value_398 = _Cell(value_397)
                                    value_399 = capture1.get()
                                    value_400 = _storage._copy_e18b50ad06c684(value_399, True)
                                    value_401 = _Cell(value_400)
                                    value_402 = capture2.get()
                                    value_403 = _storage._copy_e18b50ad06c684(value_402, True)
                                    value_404 = _Cell(value_403)
                                    value_405 = capture3.get()
                                    value_406 = _Cell(value_405)
                                    value_407 = capture4.get()
                                    value_408 = _Cell(value_407)
                                    value_409 = capture5.get()
                                    value_410 = _Cell(value_409)
                                    value_411 = capture6.get()
                                    value_412 = _Cell(value_411)
                                    return value_395(value_398, value_401, value_404, value_406, value_408, value_410, value_412)
                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_86d41ef2ef), (state, capture0, capture1, capture2, capture3, capture4, capture5, capture6,))
                            value_413 = _roots.keep(value_395(value_382, value_384, value_386, value_388, value_390, value_392, value_394))
                            value_414 = _Cell(value_413)
                            _stmt_stack[-1].append(value_414)
                            value_415 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_376, value_377, value_378, value_379, value_380, value_414)
                            _stmt_stack[-1].append(value_415)
                            value_416 = _Cell(value_415)
                            _stmt_stack[-1].append(value_416)
                            value_417 = _roots.keep(_Vector([value_416], 1))
                            local_t2p_l1448_57f6fbc394_417 = _roots.bind(_Cell(value_417))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_419 = _roots.keep(local_t2p_l1448_57f6fbc394_417)
                        value_420 = value_419
                    value_421 = _Cell(value_420)
                    _stmt_stack[-1].append(value_421)
                    value_422 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_371, value_373, value_375, value_421)
                    _stmt_stack[-1].append(value_422)
                    value_423 = value_422
            except (_Return, _Thrown) as _stmt_error:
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
                        value_424 = local_t2p_l1418_902e7ed3e9_3.get()
                        local_t2p_l1449_bccc8241d6_424 = value_424
                        _roots.scopes[-1].append(local_t2p_l1449_bccc8241d6_424)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_426 = local_t2p_l1449_bccc8241d6_424
                        value_427 = _Cell(value_426)
                        _stmt_stack[-1].append(value_427)
                        value_428 = "write"
                        value_429 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_428,))
                        _stmt_stack[-1].append(value_429)
                        value_430 = _Cell(value_429)
                        _stmt_stack[-1].append(value_430)
                        value_431 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_427, value_430)
                        _stmt_stack[-1].append(value_431)
                        local_t2p_l1450_b5967a632e_431 = value_431
                        _roots.scopes[-1].append(local_t2p_l1450_b5967a632e_431)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_433 = local_t2p_l1449_bccc8241d6_424
                        value_434 = _Cell(value_433)
                        _stmt_stack[-1].append(value_434)
                        value_435 = local_t2p_l1450_b5967a632e_431
                        value_436 = _Cell(value_435)
                        _stmt_stack[-1].append(value_436)
                        value_437 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_434, value_436)
                        _stmt_stack[-1].append(value_437)
                        local_t2p_l1451_1d76c18c75_437 = value_437
                        _roots.scopes[-1].append(local_t2p_l1451_1d76c18c75_437)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_439 = local_t2p_l1451_1d76c18c75_437
                    value_440 = _Cell(value_439)
                    _stmt_stack[-1].append(value_440)
                    value_441 = local_t2p_l1449_bccc8241d6_424
                    value_442 = _Cell(value_441)
                    _stmt_stack[-1].append(value_442)
                    value_443 = local_t2p_l1450_b5967a632e_431
                    value_444 = _Cell(value_443)
                    _stmt_stack[-1].append(value_444)
                    with _roots.heap.scope_context:
                        try:
                            value_445 = "}"
                            value_446 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_445,))
                            value_447 = _Cell(value_446)
                            value_448 = _Vector([value_447], 1)
                            local_t2p_l1452_e5cf3b933a_448 = _roots.bind(_Cell(value_448))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_450 = _roots.keep(local_t2p_l1452_e5cf3b933a_448)
                        value_451 = value_450
                    value_452 = _Cell(value_451)
                    _stmt_stack[-1].append(value_452)
                    value_453 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_440, value_442, value_444, value_452)
                    _stmt_stack[-1].append(value_453)
                    value_454 = value_453
            except (_Return, _Thrown) as _stmt_error:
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
                value_455 = local_t2p_l1426_ff7fc8d328_26
                value_456 = _Cell(value_455)
                _stmt_stack[-1].append(value_456)
                value_457 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_456)
                _stmt_stack[-1].append(value_457)
                _roots.operands[0].append(value_457)
                return value_457
            except (_Return, _Thrown) as _stmt_error:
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
                value_458 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_458)
                return value_458
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7(state, local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, local_t2p_l1629_225115dc4e_2, local_t2p_l1630_53c0918757_3, local_t2p_l1631_2c12d76c13_4, local_t2p_l1632_02766829db_5, local_t2p_l1633_6d1d37446e_6):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7, unit_00ad6fb9aff2, unit_232313f05355, unit_4d89f1d7a209, unit_8bbb157562b1, unit_8fa2f7a08b7e, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac2a4879f67a, unit_ac73ed8aef22, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7 = True
    with state._heap.frame(state, (local_t2p_l1627_840b758a66_0, local_t2p_l1628_92e2eb1007_1, local_t2p_l1629_225115dc4e_2, local_t2p_l1630_53c0918757_3, local_t2p_l1631_2c12d76c13_4, local_t2p_l1632_02766829db_5, local_t2p_l1633_6d1d37446e_6,)) as _roots:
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
                local_t2p_l1634_7cf79ce4ca_10 = value_10
                _roots.scopes[-1].append(local_t2p_l1634_7cf79ce4ca_10)
            except (_Return, _Thrown) as _stmt_error:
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
                value_12 = _Cell("items")
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(False)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                local_t2p_l1635_2082b84d04_14 = value_14
                _roots.scopes[-1].append(local_t2p_l1635_2082b84d04_14)
            except (_Return, _Thrown) as _stmt_error:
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
                value_16 = _Cell("rest")
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(False)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_16, value_17)
                _stmt_stack[-1].append(value_18)
                local_t2p_l1636_4c9d6a5726_18 = value_18
                _roots.scopes[-1].append(local_t2p_l1636_4c9d6a5726_18)
            except (_Return, _Thrown) as _stmt_error:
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
                value_20 = _Cell("optinStart")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(False)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                local_t2p_l1637_e0c92e45a2_22 = value_22
                _roots.scopes[-1].append(local_t2p_l1637_e0c92e45a2_22)
            except (_Return, _Thrown) as _stmt_error:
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
                value_24 = _Cell("optoutStart")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l1638_d4f7f28a68_26 = value_26
                _roots.scopes[-1].append(local_t2p_l1638_d4f7f28a68_26)
            except (_Return, _Thrown) as _stmt_error:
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
                value_28 = _Cell("outputVar")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l1639_87f990c5d2_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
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
                value_32 = local_t2p_l1634_7cf79ce4ca_10
                value_33 = _Cell(value_32)
                _stmt_stack[-1].append(value_33)
                value_34 = local_t2p_l1632_02766829db_5.get()
                _stmt_stack[-1].append(value_34)
                value_35 = _Cell(value_34)
                _stmt_stack[-1].append(value_35)
                value_36 = _Cell("_zod")
                _stmt_stack[-1].append(value_36)
                value_37 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_35, value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = _Cell(value_37)
                _stmt_stack[-1].append(value_38)
                value_39 = _Cell("def")
                _stmt_stack[-1].append(value_39)
                value_40 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_38, value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = _Cell(value_40)
                _stmt_stack[-1].append(value_41)
                value_42 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_33, value_41)
            except (_Return, _Thrown) as _stmt_error:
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
                value_43 = local_t2p_l1635_2082b84d04_14
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l1634_7cf79ce4ca_10
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell("items")
                _stmt_stack[-1].append(value_49)
                value_50 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_44, value_51)
            except (_Return, _Thrown) as _stmt_error:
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
                value_53 = local_t2p_l1636_4c9d6a5726_18
                value_54 = _Cell(value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = local_t2p_l1634_7cf79ce4ca_10
                value_56 = _Cell(value_55)
                _stmt_stack[-1].append(value_56)
                value_57 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_56)
                _stmt_stack[-1].append(value_57)
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = _Cell("rest")
                _stmt_stack[-1].append(value_59)
                value_60 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_58, value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell(value_60)
                _stmt_stack[-1].append(value_61)
                value_62 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_54, value_61)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_63 = local_t2p_l1630_53c0918757_3.get()
                        local_t2p_l1640_8725a5edfe_63 = value_63
                        _roots.scopes[-1].append(local_t2p_l1640_8725a5edfe_63)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_65 = local_t2p_l1640_8725a5edfe_63
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = "write"
                        value_68 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_67,))
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_66, value_69)
                        _stmt_stack[-1].append(value_70)
                        local_t2p_l1641_809b853bb8_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l1641_809b853bb8_70)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_72 = local_t2p_l1640_8725a5edfe_63
                        value_73 = _Cell(value_72)
                        _stmt_stack[-1].append(value_73)
                        value_74 = local_t2p_l1641_809b853bb8_70
                        value_75 = _Cell(value_74)
                        _stmt_stack[-1].append(value_75)
                        value_76 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_73, value_75)
                        _stmt_stack[-1].append(value_76)
                        local_t2p_l1642_fac0e2f49c_76 = value_76
                        _roots.scopes[-1].append(local_t2p_l1642_fac0e2f49c_76)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_78 = local_t2p_l1642_fac0e2f49c_76
                    value_79 = _Cell(value_78)
                    _stmt_stack[-1].append(value_79)
                    value_80 = local_t2p_l1640_8725a5edfe_63
                    value_81 = _Cell(value_80)
                    _stmt_stack[-1].append(value_81)
                    value_82 = local_t2p_l1641_809b853bb8_70
                    value_83 = _Cell(value_82)
                    _stmt_stack[-1].append(value_83)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_84 = "if (!Array.isArray("
                            value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                            _stmt_stack[-1].append(value_85)
                            value_86 = _Cell(value_85)
                            _stmt_stack[-1].append(value_86)
                            value_87 = local_t2p_l1633_6d1d37446e_6.get()
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = ")) return INVALID;"
                            value_92 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_91,))
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_90, value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = _Cell(value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_86, value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _Cell(value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _roots.keep(_Vector([value_97], 1))
                            local_t2p_l1643_d4ad2a95d2_98 = _roots.bind(_Cell(value_98))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_100 = _roots.keep(local_t2p_l1643_d4ad2a95d2_98)
                        value_101 = value_100
                    value_102 = _Cell(value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_79, value_81, value_83, value_102)
                    _stmt_stack[-1].append(value_103)
                    value_104 = value_103
            except (_Return, _Thrown) as _stmt_error:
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
                value_105 = local_t2p_l1637_e0c92e45a2_22
                value_106 = _Cell(value_105)
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67571")
                _stmt_stack[-1].append(value_107)
                value_108 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_108)
                value_109 = _Cell(2.0)
                _stmt_stack[-1].append(value_109)
                value_110 = _Cell("function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // Mirrors the runtime: optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}")
                _stmt_stack[-1].append(value_110)
                value_111 = _Cell(True)
                _stmt_stack[-1].append(value_111)
                value_112 = _Cell(True)
                _stmt_stack[-1].append(value_112)
                def value_113():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_113()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8), (state, ))
                value_114 = _roots.keep(value_113())
                value_115 = _Cell(value_114)
                _stmt_stack[-1].append(value_115)
                value_116 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_107, value_108, value_109, value_110, value_111, value_112, value_115)
                _stmt_stack[-1].append(value_116)
                value_117 = _Cell(value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_118)
                value_119 = _Cell(value_118)
                _stmt_stack[-1].append(value_119)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_120 = local_t2p_l1635_2082b84d04_14
                        value_121 = _Cell(value_120)
                        _stmt_stack[-1].append(value_121)
                        value_122 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = "optin"
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = _roots.keep(_Vector([value_123, value_126], 2))
                        local_t2p_l1644_911c238d9f_127 = _roots.bind(_Cell(value_127))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_129 = _roots.keep(local_t2p_l1644_911c238d9f_127)
                    value_130 = value_129
                value_131 = _Cell(value_130)
                _stmt_stack[-1].append(value_131)
                value_132 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_132)
                value_133 = _Cell(True)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_117, value_119, value_131, value_132, value_133)
                _stmt_stack[-1].append(value_134)
                value_135 = _Cell(value_134)
                _stmt_stack[-1].append(value_135)
                value_136 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_106, value_135)
            except (_Return, _Thrown) as _stmt_error:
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
                value_137 = local_t2p_l1638_d4f7f28a68_26
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67571")
                _stmt_stack[-1].append(value_139)
                value_140 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_140)
                value_141 = _Cell(2.0)
                _stmt_stack[-1].append(value_141)
                value_142 = _Cell("function getTupleOptStart(items, key) {\n    for (let i = items.length - 1; i >= 0; i--) {\n        // Mirrors the runtime: optin is a three-rung ladder so any rung above `undefined` permits an absent slot; optout stays two-valued.\n        const omittable = key === \"optin\" ? items[i]._zod.optin !== undefined : items[i]._zod.optout === \"optional\";\n        if (!omittable)\n            return i + 1;\n    }\n    return 0;\n}")
                _stmt_stack[-1].append(value_142)
                value_143 = _Cell(True)
                _stmt_stack[-1].append(value_143)
                value_144 = _Cell(True)
                _stmt_stack[-1].append(value_144)
                def value_145():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_145()
                    return _Function(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, invoke, clone, state._function_code(unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8), (state, ))
                value_146 = _roots.keep(value_145())
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_139, value_140, value_141, value_142, value_143, value_144, value_147)
                _stmt_stack[-1].append(value_148)
                value_149 = _Cell(value_148)
                _stmt_stack[-1].append(value_149)
                value_150 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_150)
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_152 = local_t2p_l1635_2082b84d04_14
                        value_153 = _Cell(value_152)
                        _stmt_stack[-1].append(value_153)
                        value_154 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_153)
                        _stmt_stack[-1].append(value_154)
                        value_155 = _Cell(value_154)
                        _stmt_stack[-1].append(value_155)
                        value_156 = "optout"
                        value_157 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_156,))
                        _stmt_stack[-1].append(value_157)
                        value_158 = _Cell(value_157)
                        _stmt_stack[-1].append(value_158)
                        value_159 = _roots.keep(_Vector([value_155, value_158], 2))
                        local_t2p_l1645_351ce8d156_159 = _roots.bind(_Cell(value_159))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_161 = _roots.keep(local_t2p_l1645_351ce8d156_159)
                    value_162 = value_161
                value_163 = _Cell(value_162)
                _stmt_stack[-1].append(value_163)
                value_164 = _Cell("getTupleOptStart")
                _stmt_stack[-1].append(value_164)
                value_165 = _Cell(True)
                _stmt_stack[-1].append(value_165)
                value_166 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_149, value_151, value_163, value_164, value_165)
                _stmt_stack[-1].append(value_166)
                value_167 = _Cell(value_166)
                _stmt_stack[-1].append(value_167)
                value_168 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_138, value_167)
            except (_Return, _Thrown) as _stmt_error:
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
                value_169 = local_t2p_l1636_4c9d6a5726_18
                value_170 = _Cell(value_169)
                _stmt_stack[-1].append(value_170)
                value_171 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_170)
                _stmt_stack[-1].append(value_171)
                value_172 = _Cell(value_171)
                _stmt_stack[-1].append(value_172)
                value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_172)
                if value_173:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_174 = local_t2p_l1630_53c0918757_3.get()
                                local_t2p_l1646_078e8ba391_174 = value_174
                                _roots.scopes[-1].append(local_t2p_l1646_078e8ba391_174)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_176 = local_t2p_l1646_078e8ba391_174
                                value_177 = _Cell(value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = "write"
                                value_179 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_178,))
                                _stmt_stack[-1].append(value_179)
                                value_180 = _Cell(value_179)
                                _stmt_stack[-1].append(value_180)
                                value_181 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_177, value_180)
                                _stmt_stack[-1].append(value_181)
                                local_t2p_l1647_caa9f391ae_181 = value_181
                                _roots.scopes[-1].append(local_t2p_l1647_caa9f391ae_181)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_183 = local_t2p_l1646_078e8ba391_174
                                value_184 = _Cell(value_183)
                                _stmt_stack[-1].append(value_184)
                                value_185 = local_t2p_l1647_caa9f391ae_181
                                value_186 = _Cell(value_185)
                                _stmt_stack[-1].append(value_186)
                                value_187 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_184, value_186)
                                _stmt_stack[-1].append(value_187)
                                local_t2p_l1648_8c5590b543_187 = value_187
                                _roots.scopes[-1].append(local_t2p_l1648_8c5590b543_187)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_189 = local_t2p_l1648_8c5590b543_187
                            value_190 = _Cell(value_189)
                            _stmt_stack[-1].append(value_190)
                            value_191 = local_t2p_l1646_078e8ba391_174
                            value_192 = _Cell(value_191)
                            _stmt_stack[-1].append(value_192)
                            value_193 = local_t2p_l1647_caa9f391ae_181
                            value_194 = _Cell(value_193)
                            _stmt_stack[-1].append(value_194)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_195 = "if ("
                                    value_196 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_195,))
                                    _stmt_stack[-1].append(value_196)
                                    value_197 = _Cell(value_196)
                                    _stmt_stack[-1].append(value_197)
                                    value_198 = local_t2p_l1633_6d1d37446e_6.get()
                                    _stmt_stack[-1].append(value_198)
                                    value_199 = _Cell(value_198)
                                    _stmt_stack[-1].append(value_199)
                                    value_200 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_199)
                                    _stmt_stack[-1].append(value_200)
                                    value_201 = _Cell(value_200)
                                    _stmt_stack[-1].append(value_201)
                                    value_202 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_197, value_201)
                                    _stmt_stack[-1].append(value_202)
                                    value_203 = _Cell(value_202)
                                    _stmt_stack[-1].append(value_203)
                                    value_204 = ".length < "
                                    value_205 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_204,))
                                    _stmt_stack[-1].append(value_205)
                                    value_206 = _Cell(value_205)
                                    _stmt_stack[-1].append(value_206)
                                    value_207 = local_t2p_l1637_e0c92e45a2_22
                                    value_208 = _Cell(value_207)
                                    _stmt_stack[-1].append(value_208)
                                    value_209 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_208)
                                    _stmt_stack[-1].append(value_209)
                                    value_210 = _Cell(value_209)
                                    _stmt_stack[-1].append(value_210)
                                    value_211 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_210)
                                    _stmt_stack[-1].append(value_211)
                                    value_212 = _Cell(value_211)
                                    _stmt_stack[-1].append(value_212)
                                    value_213 = ") return INVALID;"
                                    value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_213,))
                                    _stmt_stack[-1].append(value_214)
                                    value_215 = _Cell(value_214)
                                    _stmt_stack[-1].append(value_215)
                                    value_216 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_212, value_215)
                                    _stmt_stack[-1].append(value_216)
                                    value_217 = _Cell(value_216)
                                    _stmt_stack[-1].append(value_217)
                                    value_218 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_206, value_217)
                                    _stmt_stack[-1].append(value_218)
                                    value_219 = _Cell(value_218)
                                    _stmt_stack[-1].append(value_219)
                                    value_220 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_203, value_219)
                                    _stmt_stack[-1].append(value_220)
                                    value_221 = _Cell(value_220)
                                    _stmt_stack[-1].append(value_221)
                                    value_222 = _roots.keep(_Vector([value_221], 1))
                                    local_t2p_l1649_35b3f8847f_222 = _roots.bind(_Cell(value_222))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_224 = _roots.keep(local_t2p_l1649_35b3f8847f_222)
                                value_225 = value_224
                            value_226 = _Cell(value_225)
                            _stmt_stack[-1].append(value_226)
                            value_227 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_190, value_192, value_194, value_226)
                            _stmt_stack[-1].append(value_227)
                            value_228 = value_227
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_229 = local_t2p_l1630_53c0918757_3.get()
                                local_t2p_l1650_2056037574_229 = value_229
                                _roots.scopes[-1].append(local_t2p_l1650_2056037574_229)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_231 = local_t2p_l1650_2056037574_229
                                value_232 = _Cell(value_231)
                                _stmt_stack[-1].append(value_232)
                                value_233 = "write"
                                value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                                _stmt_stack[-1].append(value_234)
                                value_235 = _Cell(value_234)
                                _stmt_stack[-1].append(value_235)
                                value_236 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_232, value_235)
                                _stmt_stack[-1].append(value_236)
                                local_t2p_l1651_c6cff4643a_236 = value_236
                                _roots.scopes[-1].append(local_t2p_l1651_c6cff4643a_236)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_238 = local_t2p_l1650_2056037574_229
                                value_239 = _Cell(value_238)
                                _stmt_stack[-1].append(value_239)
                                value_240 = local_t2p_l1651_c6cff4643a_236
                                value_241 = _Cell(value_240)
                                _stmt_stack[-1].append(value_241)
                                value_242 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_239, value_241)
                                _stmt_stack[-1].append(value_242)
                                local_t2p_l1652_9702237bc9_242 = value_242
                                _roots.scopes[-1].append(local_t2p_l1652_9702237bc9_242)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_244 = local_t2p_l1652_9702237bc9_242
                            value_245 = _Cell(value_244)
                            _stmt_stack[-1].append(value_245)
                            value_246 = local_t2p_l1650_2056037574_229
                            value_247 = _Cell(value_246)
                            _stmt_stack[-1].append(value_247)
                            value_248 = local_t2p_l1651_c6cff4643a_236
                            value_249 = _Cell(value_248)
                            _stmt_stack[-1].append(value_249)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_250 = "if ("
                                    value_251 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_250,))
                                    _stmt_stack[-1].append(value_251)
                                    value_252 = _Cell(value_251)
                                    _stmt_stack[-1].append(value_252)
                                    value_253 = local_t2p_l1633_6d1d37446e_6.get()
                                    _stmt_stack[-1].append(value_253)
                                    value_254 = _Cell(value_253)
                                    _stmt_stack[-1].append(value_254)
                                    value_255 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_254)
                                    _stmt_stack[-1].append(value_255)
                                    value_256 = _Cell(value_255)
                                    _stmt_stack[-1].append(value_256)
                                    value_257 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_252, value_256)
                                    _stmt_stack[-1].append(value_257)
                                    value_258 = _Cell(value_257)
                                    _stmt_stack[-1].append(value_258)
                                    value_259 = ".length < "
                                    value_260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_259,))
                                    _stmt_stack[-1].append(value_260)
                                    value_261 = _Cell(value_260)
                                    _stmt_stack[-1].append(value_261)
                                    value_262 = local_t2p_l1637_e0c92e45a2_22
                                    value_263 = _Cell(value_262)
                                    _stmt_stack[-1].append(value_263)
                                    value_264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_263)
                                    _stmt_stack[-1].append(value_264)
                                    value_265 = _Cell(value_264)
                                    _stmt_stack[-1].append(value_265)
                                    value_266 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_265)
                                    _stmt_stack[-1].append(value_266)
                                    value_267 = _Cell(value_266)
                                    _stmt_stack[-1].append(value_267)
                                    value_268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_261, value_267)
                                    _stmt_stack[-1].append(value_268)
                                    value_269 = _Cell(value_268)
                                    _stmt_stack[-1].append(value_269)
                                    value_270 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_258, value_269)
                                    _stmt_stack[-1].append(value_270)
                                    value_271 = _Cell(value_270)
                                    _stmt_stack[-1].append(value_271)
                                    value_272 = " || "
                                    value_273 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_272,))
                                    _stmt_stack[-1].append(value_273)
                                    value_274 = _Cell(value_273)
                                    _stmt_stack[-1].append(value_274)
                                    value_275 = local_t2p_l1633_6d1d37446e_6.get()
                                    _stmt_stack[-1].append(value_275)
                                    value_276 = _Cell(value_275)
                                    _stmt_stack[-1].append(value_276)
                                    value_277 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_276)
                                    _stmt_stack[-1].append(value_277)
                                    value_278 = _Cell(value_277)
                                    _stmt_stack[-1].append(value_278)
                                    value_279 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_274, value_278)
                                    _stmt_stack[-1].append(value_279)
                                    value_280 = _Cell(value_279)
                                    _stmt_stack[-1].append(value_280)
                                    value_281 = ".length > "
                                    value_282 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_281,))
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = local_t2p_l1635_2082b84d04_14
                                    value_285 = _Cell(value_284)
                                    _stmt_stack[-1].append(value_285)
                                    value_286 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_285)
                                    _stmt_stack[-1].append(value_286)
                                    value_287 = _Cell(value_286)
                                    _stmt_stack[-1].append(value_287)
                                    value_288 = _Cell("length")
                                    _stmt_stack[-1].append(value_288)
                                    value_289 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_287, value_288)
                                    _stmt_stack[-1].append(value_289)
                                    value_290 = _Cell(value_289)
                                    _stmt_stack[-1].append(value_290)
                                    value_291 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_290)
                                    _stmt_stack[-1].append(value_291)
                                    value_292 = _Cell(value_291)
                                    _stmt_stack[-1].append(value_292)
                                    value_293 = ") return INVALID;"
                                    value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                                    _stmt_stack[-1].append(value_294)
                                    value_295 = _Cell(value_294)
                                    _stmt_stack[-1].append(value_295)
                                    value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_292, value_295)
                                    _stmt_stack[-1].append(value_296)
                                    value_297 = _Cell(value_296)
                                    _stmt_stack[-1].append(value_297)
                                    value_298 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_283, value_297)
                                    _stmt_stack[-1].append(value_298)
                                    value_299 = _Cell(value_298)
                                    _stmt_stack[-1].append(value_299)
                                    value_300 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_280, value_299)
                                    _stmt_stack[-1].append(value_300)
                                    value_301 = _Cell(value_300)
                                    _stmt_stack[-1].append(value_301)
                                    value_302 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_271, value_301)
                                    _stmt_stack[-1].append(value_302)
                                    value_303 = _Cell(value_302)
                                    _stmt_stack[-1].append(value_303)
                                    value_304 = _roots.keep(_Vector([value_303], 1))
                                    local_t2p_l1653_8a65f493a7_304 = _roots.bind(_Cell(value_304))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_306 = _roots.keep(local_t2p_l1653_8a65f493a7_304)
                                value_307 = value_306
                            value_308 = _Cell(value_307)
                            _stmt_stack[-1].append(value_308)
                            value_309 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_245, value_247, value_249, value_308)
                            _stmt_stack[-1].append(value_309)
                            value_310 = value_309
                    except (_Return, _Thrown) as _stmt_error:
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
                value_311 = local_t2p_l1639_87f990c5d2_30.get()
                _stmt_stack[-1].append(value_311)
                value_312 = _Cell(value_311)
                _stmt_stack[-1].append(value_312)
                value_313 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_313)
                value_314 = _Cell("newVar")
                _stmt_stack[-1].append(value_314)
                value_315 = _Cell(1.0)
                _stmt_stack[-1].append(value_315)
                value_316 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_316)
                value_317 = _Cell(True)
                _stmt_stack[-1].append(value_317)
                value_318 = _Cell(True)
                _stmt_stack[-1].append(value_318)
                def value_319():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_319()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_320 = _roots.keep(value_319())
                value_321 = _Cell(value_320)
                _stmt_stack[-1].append(value_321)
                value_322 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_313, value_314, value_315, value_316, value_317, value_318, value_321)
                _stmt_stack[-1].append(value_322)
                value_323 = _Cell(value_322)
                _stmt_stack[-1].append(value_323)
                value_324 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_324)
                value_325 = _Cell(value_324)
                _stmt_stack[-1].append(value_325)
                with _roots.heap.scope_context:
                    try:
                        value_326 = local_t2p_l1631_2c12d76c13_4.get()
                        value_327 = _Cell(value_326)
                        value_328 = _Vector([value_327], 1)
                        local_t2p_l1654_2f434f69d8_328 = _roots.bind(_Cell(value_328))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_330 = _roots.keep(local_t2p_l1654_2f434f69d8_328)
                    value_331 = value_330
                value_332 = _Cell(value_331)
                _stmt_stack[-1].append(value_332)
                value_333 = _Cell("newVar")
                _stmt_stack[-1].append(value_333)
                value_334 = _Cell(True)
                _stmt_stack[-1].append(value_334)
                value_335 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_323, value_325, value_332, value_333, value_334)
                _stmt_stack[-1].append(value_335)
                value_336 = _Cell(value_335)
                _stmt_stack[-1].append(value_336)
                value_337 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_312, value_336)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_338 = local_t2p_l1630_53c0918757_3.get()
                        local_t2p_l1655_2e621b3027_338 = value_338
                        _roots.scopes[-1].append(local_t2p_l1655_2e621b3027_338)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_340 = local_t2p_l1655_2e621b3027_338
                        value_341 = _Cell(value_340)
                        _stmt_stack[-1].append(value_341)
                        value_342 = "write"
                        value_343 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_342,))
                        _stmt_stack[-1].append(value_343)
                        value_344 = _Cell(value_343)
                        _stmt_stack[-1].append(value_344)
                        value_345 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_341, value_344)
                        _stmt_stack[-1].append(value_345)
                        local_t2p_l1656_22616d5f26_345 = value_345
                        _roots.scopes[-1].append(local_t2p_l1656_22616d5f26_345)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_347 = local_t2p_l1655_2e621b3027_338
                        value_348 = _Cell(value_347)
                        _stmt_stack[-1].append(value_348)
                        value_349 = local_t2p_l1656_22616d5f26_345
                        value_350 = _Cell(value_349)
                        _stmt_stack[-1].append(value_350)
                        value_351 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_348, value_350)
                        _stmt_stack[-1].append(value_351)
                        local_t2p_l1657_176301b59b_351 = value_351
                        _roots.scopes[-1].append(local_t2p_l1657_176301b59b_351)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_353 = local_t2p_l1657_176301b59b_351
                    value_354 = _Cell(value_353)
                    _stmt_stack[-1].append(value_354)
                    value_355 = local_t2p_l1655_2e621b3027_338
                    value_356 = _Cell(value_355)
                    _stmt_stack[-1].append(value_356)
                    value_357 = local_t2p_l1656_22616d5f26_345
                    value_358 = _Cell(value_357)
                    _stmt_stack[-1].append(value_358)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_359 = "const "
                            value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                            _stmt_stack[-1].append(value_360)
                            value_361 = _Cell(value_360)
                            _stmt_stack[-1].append(value_361)
                            value_362 = local_t2p_l1639_87f990c5d2_30.get()
                            _stmt_stack[-1].append(value_362)
                            value_363 = _Cell(value_362)
                            _stmt_stack[-1].append(value_363)
                            value_364 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_363)
                            _stmt_stack[-1].append(value_364)
                            value_365 = _Cell(value_364)
                            _stmt_stack[-1].append(value_365)
                            value_366 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_365)
                            _stmt_stack[-1].append(value_366)
                            value_367 = _Cell(value_366)
                            _stmt_stack[-1].append(value_367)
                            value_368 = " = [];"
                            value_369 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_368,))
                            _stmt_stack[-1].append(value_369)
                            value_370 = _Cell(value_369)
                            _stmt_stack[-1].append(value_370)
                            value_371 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_367, value_370)
                            _stmt_stack[-1].append(value_371)
                            value_372 = _Cell(value_371)
                            _stmt_stack[-1].append(value_372)
                            value_373 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_361, value_372)
                            _stmt_stack[-1].append(value_373)
                            value_374 = _Cell(value_373)
                            _stmt_stack[-1].append(value_374)
                            value_375 = _roots.keep(_Vector([value_374], 1))
                            local_t2p_l1658_8720df9d88_375 = _roots.bind(_Cell(value_375))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_377 = _roots.keep(local_t2p_l1658_8720df9d88_375)
                        value_378 = value_377
                    value_379 = _Cell(value_378)
                    _stmt_stack[-1].append(value_379)
                    value_380 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_354, value_356, value_358, value_379)
                    _stmt_stack[-1].append(value_380)
                    value_381 = value_380
            except (_Return, _Thrown) as _stmt_error:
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
                        value_382 = _Cell("i")
                        _stmt_stack[-1].append(value_382)
                        value_383 = _Cell(True)
                        _stmt_stack[-1].append(value_383)
                        value_384 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_382, value_383)
                        _stmt_stack[-1].append(value_384)
                        local_t2p_l1659_bbf23fe095_384 = _roots.bind(_Cell(value_384))
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_386 = local_t2p_l1659_bbf23fe095_384.get()
                        _stmt_stack[-1].append(value_386)
                        value_387 = _Cell(value_386)
                        _stmt_stack[-1].append(value_387)
                        value_388 = 0.0
                        value_389 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_388,))
                        _stmt_stack[-1].append(value_389)
                        value_390 = _Cell(value_389)
                        _stmt_stack[-1].append(value_390)
                        value_391 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_387, value_390)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_392 = local_t2p_l1659_bbf23fe095_384.get()
                        _stmt_stack[-1].append(value_392)
                        value_393 = _Cell(value_392)
                        _stmt_stack[-1].append(value_393)
                        value_394 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_393)
                        _stmt_stack[-1].append(value_394)
                        local_t2p_l1659_bbf23fe095_384.value = value_394
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_395 = local_t2p_l1659_bbf23fe095_384.get()
                                _stmt_stack[-1].append(value_395)
                                value_396 = _Cell(value_395)
                                _stmt_stack[-1].append(value_396)
                                value_397 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_396)
                                _stmt_stack[-1].append(value_397)
                                value_398 = _Cell(value_397)
                                _stmt_stack[-1].append(value_398)
                                value_399 = local_t2p_l1635_2082b84d04_14
                                value_400 = _Cell(value_399)
                                _stmt_stack[-1].append(value_400)
                                value_401 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_400)
                                _stmt_stack[-1].append(value_401)
                                value_402 = _Cell(value_401)
                                _stmt_stack[-1].append(value_402)
                                value_403 = _Cell("length")
                                _stmt_stack[-1].append(value_403)
                                value_404 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_402, value_403)
                                _stmt_stack[-1].append(value_404)
                                value_405 = _Cell(value_404)
                                _stmt_stack[-1].append(value_405)
                                value_406 = _Cell("Lt")
                                _stmt_stack[-1].append(value_406)
                                value_407 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_398, value_405, value_406)
                                value_408 = value_407
                                value_409 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_408,))
                                _stmt_stack[-1].append(value_409)
                                value_410 = _Cell(value_409)
                                _stmt_stack[-1].append(value_410)
                                value_411 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_410)
                                value_412 = value_411
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_412:
                                break
                            try:
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_413 = _Cell("itemSchema")
                                        _stmt_stack[-1].append(value_413)
                                        value_414 = _Cell(False)
                                        _stmt_stack[-1].append(value_414)
                                        value_415 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_413, value_414)
                                        _stmt_stack[-1].append(value_415)
                                        local_t2p_l1660_fd26f1426b_415 = _roots.bind(_Cell(value_415))
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_417 = local_t2p_l1660_fd26f1426b_415.get()
                                        _stmt_stack[-1].append(value_417)
                                        value_418 = _Cell(value_417)
                                        _stmt_stack[-1].append(value_418)
                                        value_419 = local_t2p_l1635_2082b84d04_14
                                        value_420 = _Cell(value_419)
                                        _stmt_stack[-1].append(value_420)
                                        value_421 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_420)
                                        _stmt_stack[-1].append(value_421)
                                        value_422 = _Cell(value_421)
                                        _stmt_stack[-1].append(value_422)
                                        value_423 = local_t2p_l1659_bbf23fe095_384.get()
                                        _stmt_stack[-1].append(value_423)
                                        value_424 = _Cell(value_423)
                                        _stmt_stack[-1].append(value_424)
                                        value_425 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_424)
                                        _stmt_stack[-1].append(value_425)
                                        value_426 = _Cell(value_425)
                                        _stmt_stack[-1].append(value_426)
                                        value_427 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGetKey_355090____bdef24c7ca(state, value_422, value_426)
                                        _stmt_stack[-1].append(value_427)
                                        value_428 = _Cell(value_427)
                                        _stmt_stack[-1].append(value_428)
                                        value_429 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_418, value_428)
                                    except (_Return, _Thrown) as _stmt_error:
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
                                        value_430 = local_t2p_l1659_bbf23fe095_384.get()
                                        _stmt_stack[-1].append(value_430)
                                        value_431 = _Cell(value_430)
                                        _stmt_stack[-1].append(value_431)
                                        value_432 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_431)
                                        _stmt_stack[-1].append(value_432)
                                        value_433 = _Cell(value_432)
                                        _stmt_stack[-1].append(value_433)
                                        value_434 = local_t2p_l1638_d4f7f28a68_26
                                        value_435 = _Cell(value_434)
                                        _stmt_stack[-1].append(value_435)
                                        value_436 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_435)
                                        _stmt_stack[-1].append(value_436)
                                        value_437 = _Cell(value_436)
                                        _stmt_stack[-1].append(value_437)
                                        value_438 = _Cell("Ge")
                                        _stmt_stack[-1].append(value_438)
                                        value_439 = unit_232313f05355.fn_t2p_rt_core_ts_jsRelational_367694____976b4adf7a(state, value_433, value_437, value_438)
                                        value_440 = value_439
                                        value_441 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_440,))
                                        _stmt_stack[-1].append(value_441)
                                        value_442 = _Cell(value_441)
                                        _stmt_stack[-1].append(value_442)
                                        value_443 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_442)
                                        if value_443:
                                            def value_444():
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_445 = local_t2p_l1630_53c0918757_3.get()
                                                            local_t2p_l1661_52dbb4c987_445 = value_445
                                                            _roots.scopes[-1].append(local_t2p_l1661_52dbb4c987_445)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_447 = local_t2p_l1661_52dbb4c987_445
                                                            value_448 = _Cell(value_447)
                                                            _stmt_stack[-1].append(value_448)
                                                            value_449 = "write"
                                                            value_450 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_449,))
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = _Cell(value_450)
                                                            _stmt_stack[-1].append(value_451)
                                                            value_452 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_448, value_451)
                                                            _stmt_stack[-1].append(value_452)
                                                            local_t2p_l1662_2eeae88397_452 = value_452
                                                            _roots.scopes[-1].append(local_t2p_l1662_2eeae88397_452)
                                                        with _roots.heap.statement_context:
                                                            value_454 = local_t2p_l1661_52dbb4c987_445
                                                            value_455 = _Cell(value_454)
                                                            _stmt_stack[-1].append(value_455)
                                                            value_456 = local_t2p_l1662_2eeae88397_452
                                                            value_457 = _Cell(value_456)
                                                            _stmt_stack[-1].append(value_457)
                                                            value_458 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_455, value_457)
                                                            _stmt_stack[-1].append(value_458)
                                                            local_t2p_l1663_6fcafa651f_458 = value_458
                                                            _roots.scopes[-1].append(local_t2p_l1663_6fcafa651f_458)
                                                        value_460 = local_t2p_l1663_6fcafa651f_458
                                                        value_461 = _Cell(value_460)
                                                        _stmt_stack[-1].append(value_461)
                                                        value_462 = local_t2p_l1661_52dbb4c987_445
                                                        value_463 = _Cell(value_462)
                                                        _stmt_stack[-1].append(value_463)
                                                        value_464 = local_t2p_l1662_2eeae88397_452
                                                        value_465 = _Cell(value_464)
                                                        _stmt_stack[-1].append(value_465)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_466 = "if ("
                                                                value_467 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_466,))
                                                                _stmt_stack[-1].append(value_467)
                                                                value_468 = _Cell(value_467)
                                                                _stmt_stack[-1].append(value_468)
                                                                value_469 = local_t2p_l1639_87f990c5d2_30.get()
                                                                _stmt_stack[-1].append(value_469)
                                                                value_470 = _Cell(value_469)
                                                                _stmt_stack[-1].append(value_470)
                                                                value_471 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_470)
                                                                _stmt_stack[-1].append(value_471)
                                                                value_472 = _Cell(value_471)
                                                                _stmt_stack[-1].append(value_472)
                                                                value_473 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_472)
                                                                _stmt_stack[-1].append(value_473)
                                                                value_474 = _Cell(value_473)
                                                                _stmt_stack[-1].append(value_474)
                                                                value_475 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_468, value_474)
                                                                _stmt_stack[-1].append(value_475)
                                                                value_476 = _Cell(value_475)
                                                                _stmt_stack[-1].append(value_476)
                                                                value_477 = ".length === "
                                                                value_478 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_477,))
                                                                _stmt_stack[-1].append(value_478)
                                                                value_479 = _Cell(value_478)
                                                                _stmt_stack[-1].append(value_479)
                                                                value_480 = local_t2p_l1659_bbf23fe095_384.get()
                                                                _stmt_stack[-1].append(value_480)
                                                                value_481 = _Cell(value_480)
                                                                _stmt_stack[-1].append(value_481)
                                                                value_482 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_481)
                                                                _stmt_stack[-1].append(value_482)
                                                                value_483 = _Cell(value_482)
                                                                _stmt_stack[-1].append(value_483)
                                                                value_484 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_483)
                                                                _stmt_stack[-1].append(value_484)
                                                                value_485 = _Cell(value_484)
                                                                _stmt_stack[-1].append(value_485)
                                                                value_486 = ") {"
                                                                value_487 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_486,))
                                                                _stmt_stack[-1].append(value_487)
                                                                value_488 = _Cell(value_487)
                                                                _stmt_stack[-1].append(value_488)
                                                                value_489 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_485, value_488)
                                                                _stmt_stack[-1].append(value_489)
                                                                value_490 = _Cell(value_489)
                                                                _stmt_stack[-1].append(value_490)
                                                                value_491 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_479, value_490)
                                                                _stmt_stack[-1].append(value_491)
                                                                value_492 = _Cell(value_491)
                                                                _stmt_stack[-1].append(value_492)
                                                                value_493 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_476, value_492)
                                                                _stmt_stack[-1].append(value_493)
                                                                value_494 = _Cell(value_493)
                                                                _stmt_stack[-1].append(value_494)
                                                                value_495 = _roots.keep(_Vector([value_494], 1))
                                                                local_t2p_l1664_c9faccc141_495 = _roots.bind(_Cell(value_495))
                                                            value_497 = _roots.keep(local_t2p_l1664_c9faccc141_495)
                                                            value_498 = value_497
                                                        value_499 = _Cell(value_498)
                                                        _stmt_stack[-1].append(value_499)
                                                        value_500 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_461, value_463, value_465, value_499)
                                                        _stmt_stack[-1].append(value_500)
                                                        value_501 = value_500
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_502 = local_t2p_l1630_53c0918757_3.get()
                                                            local_t2p_l1665_b144d6a97b_502 = value_502
                                                            _roots.scopes[-1].append(local_t2p_l1665_b144d6a97b_502)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_504 = local_t2p_l1665_b144d6a97b_502
                                                            value_505 = _Cell(value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            value_506 = "indented"
                                                            value_507 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_506,))
                                                            _stmt_stack[-1].append(value_507)
                                                            value_508 = _Cell(value_507)
                                                            _stmt_stack[-1].append(value_508)
                                                            value_509 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_505, value_508)
                                                            _stmt_stack[-1].append(value_509)
                                                            local_t2p_l1666_30135c028e_509 = value_509
                                                            _roots.scopes[-1].append(local_t2p_l1666_30135c028e_509)
                                                        with _roots.heap.statement_context:
                                                            value_511 = local_t2p_l1665_b144d6a97b_502
                                                            value_512 = _Cell(value_511)
                                                            _stmt_stack[-1].append(value_512)
                                                            value_513 = local_t2p_l1666_30135c028e_509
                                                            value_514 = _Cell(value_513)
                                                            _stmt_stack[-1].append(value_514)
                                                            value_515 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_512, value_514)
                                                            _stmt_stack[-1].append(value_515)
                                                            local_t2p_l1667_c06ade3d60_515 = value_515
                                                            _roots.scopes[-1].append(local_t2p_l1667_c06ade3d60_515)
                                                        value_517 = local_t2p_l1667_c06ade3d60_515
                                                        value_518 = _Cell(value_517)
                                                        _stmt_stack[-1].append(value_518)
                                                        value_519 = local_t2p_l1665_b144d6a97b_502
                                                        value_520 = _Cell(value_519)
                                                        _stmt_stack[-1].append(value_520)
                                                        value_521 = local_t2p_l1666_30135c028e_509
                                                        value_522 = _Cell(value_521)
                                                        _stmt_stack[-1].append(value_522)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_523 = _Cell("")
                                                                _stmt_stack[-1].append(value_523)
                                                                value_524 = _Cell(1.0)
                                                                _stmt_stack[-1].append(value_524)
                                                                value_525 = _Cell("(d) => {\n                d.write(`if (${i} < ${accessor}.length) {`);\n                d.indented((d2) => {\n                    const elemVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = ${accessor}[${i}];`);\n                    const elemOutput = compileChild(d2, ctx, itemSchema, elemVar);\n                    d2.write(`${outputVar}[${i}] = ${elemOutput};`);\n                });\n                d.write(`} else {`);\n                d.indented((d2) => {\n                    // Middle rung: absence supplies nothing in its place, so truncate rather than running the item on `undefined` and keeping what it invents. Mirrors the leading gate in `handleTupleResults`.\n                    if (dropsWhenAbsent(itemSchema)) {\n                        d2.write(`${outputVar}.length = ${i};`);\n                        return;\n                    }\n                    const elemVar = newVar(ctx);\n                    const branchVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = undefined;`);\n                    d2.write(`const ${branchVar} = (() => {`);\n                    d2.indented((d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    });\n                    d2.write(`})();`);\n                    d2.write(`if (${branchVar} === INVALID || ${branchVar} === undefined) ${outputVar}.length = ${i};`);\n                    d2.write(`else ${outputVar}[${i}] = ${branchVar};`);\n                });\n                d.write(`}`);\n            }")
                                                                _stmt_stack[-1].append(value_525)
                                                                value_526 = _Cell(False)
                                                                _stmt_stack[-1].append(value_526)
                                                                value_527 = _Cell(True)
                                                                _stmt_stack[-1].append(value_527)
                                                                value_528 = local_t2p_l1631_2c12d76c13_4.get()
                                                                _stmt_stack[-1].append(value_528)
                                                                value_529 = _Cell(value_528)
                                                                _stmt_stack[-1].append(value_529)
                                                                value_530 = local_t2p_l1633_6d1d37446e_6.get()
                                                                _stmt_stack[-1].append(value_530)
                                                                value_531 = _Cell(value_530)
                                                                _stmt_stack[-1].append(value_531)
                                                                value_532 = local_t2p_l1639_87f990c5d2_30.get()
                                                                _stmt_stack[-1].append(value_532)
                                                                value_533 = _Cell(value_532)
                                                                _stmt_stack[-1].append(value_533)
                                                                value_534 = local_t2p_l1659_bbf23fe095_384.get()
                                                                _stmt_stack[-1].append(value_534)
                                                                value_535 = _Cell(value_534)
                                                                _stmt_stack[-1].append(value_535)
                                                                value_536 = local_t2p_l1660_fd26f1426b_415.get()
                                                                _stmt_stack[-1].append(value_536)
                                                                value_537 = _Cell(value_536)
                                                                _stmt_stack[-1].append(value_537)
                                                                def value_538(capture0, capture1, capture2, capture3, capture4):
                                                                    def invoke(argument5, argument6, argument7, argument8):
                                                                        return fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df(state, capture0, capture1, capture2, capture3, capture4, _Cell(argument5), _Cell(argument6), _Cell(argument7), _Cell(argument8))
                                                                    def clone():
                                                                        value_539 = capture0.get()
                                                                        value_540 = _storage._copy_e18b50ad06c684(value_539, True)
                                                                        value_541 = _Cell(value_540)
                                                                        value_542 = capture1.get()
                                                                        value_543 = _storage._copy_e18b50ad06c684(value_542, True)
                                                                        value_544 = _Cell(value_543)
                                                                        value_545 = capture2.get()
                                                                        value_546 = _Cell(value_545)
                                                                        value_547 = capture3.get()
                                                                        value_548 = _Cell(value_547)
                                                                        value_549 = capture4.get()
                                                                        value_550 = _Cell(value_549)
                                                                        return value_538(value_541, value_544, value_546, value_548, value_550)
                                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df), (state, capture0, capture1, capture2, capture3, capture4,))
                                                                value_551 = _roots.keep(value_538(value_529, value_531, value_533, value_535, value_537))
                                                                value_552 = _Cell(value_551)
                                                                _stmt_stack[-1].append(value_552)
                                                                value_553 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_523, value_524, value_525, value_526, value_527, value_552)
                                                                _stmt_stack[-1].append(value_553)
                                                                value_554 = _Cell(value_553)
                                                                _stmt_stack[-1].append(value_554)
                                                                value_555 = _roots.keep(_Vector([value_554], 1))
                                                                local_t2p_l1668_37c393edcf_555 = _roots.bind(_Cell(value_555))
                                                            value_557 = _roots.keep(local_t2p_l1668_37c393edcf_555)
                                                            value_558 = value_557
                                                        value_559 = _Cell(value_558)
                                                        _stmt_stack[-1].append(value_559)
                                                        value_560 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_518, value_520, value_522, value_559)
                                                        _stmt_stack[-1].append(value_560)
                                                        value_561 = value_560
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_562 = local_t2p_l1630_53c0918757_3.get()
                                                            local_t2p_l1669_9d7e7266e5_562 = value_562
                                                            _roots.scopes[-1].append(local_t2p_l1669_9d7e7266e5_562)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_564 = local_t2p_l1669_9d7e7266e5_562
                                                            value_565 = _Cell(value_564)
                                                            _stmt_stack[-1].append(value_565)
                                                            value_566 = "write"
                                                            value_567 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_566,))
                                                            _stmt_stack[-1].append(value_567)
                                                            value_568 = _Cell(value_567)
                                                            _stmt_stack[-1].append(value_568)
                                                            value_569 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_565, value_568)
                                                            _stmt_stack[-1].append(value_569)
                                                            local_t2p_l1670_d1f716a6cc_569 = value_569
                                                            _roots.scopes[-1].append(local_t2p_l1670_d1f716a6cc_569)
                                                        with _roots.heap.statement_context:
                                                            value_571 = local_t2p_l1669_9d7e7266e5_562
                                                            value_572 = _Cell(value_571)
                                                            _stmt_stack[-1].append(value_572)
                                                            value_573 = local_t2p_l1670_d1f716a6cc_569
                                                            value_574 = _Cell(value_573)
                                                            _stmt_stack[-1].append(value_574)
                                                            value_575 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_572, value_574)
                                                            _stmt_stack[-1].append(value_575)
                                                            local_t2p_l1671_6371ac42f6_575 = value_575
                                                            _roots.scopes[-1].append(local_t2p_l1671_6371ac42f6_575)
                                                        value_577 = local_t2p_l1671_6371ac42f6_575
                                                        value_578 = _Cell(value_577)
                                                        _stmt_stack[-1].append(value_578)
                                                        value_579 = local_t2p_l1669_9d7e7266e5_562
                                                        value_580 = _Cell(value_579)
                                                        _stmt_stack[-1].append(value_580)
                                                        value_581 = local_t2p_l1670_d1f716a6cc_569
                                                        value_582 = _Cell(value_581)
                                                        _stmt_stack[-1].append(value_582)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_583 = "}"
                                                                value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_583,))
                                                                value_585 = _Cell(value_584)
                                                                value_586 = _Vector([value_585], 1)
                                                                local_t2p_l1672_81284dc594_586 = _roots.bind(_Cell(value_586))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_588 = _roots.keep(local_t2p_l1672_81284dc594_586)
                                                            value_589 = value_588
                                                        value_590 = _Cell(value_589)
                                                        _stmt_stack[-1].append(value_590)
                                                        value_591 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_578, value_580, value_582, value_590)
                                                        _stmt_stack[-1].append(value_591)
                                                        value_592 = value_591
                                            value_444()
                                        else:
                                            def value_593():
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_594 = _Cell("elemVar")
                                                        _stmt_stack[-1].append(value_594)
                                                        value_595 = _Cell(False)
                                                        _stmt_stack[-1].append(value_595)
                                                        value_596 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_594, value_595)
                                                        _stmt_stack[-1].append(value_596)
                                                        local_t2p_l1673_422f307572_596 = value_596
                                                        _roots.scopes[-1].append(local_t2p_l1673_422f307572_596)
                                                    with _roots.heap.statement_context:
                                                        value_598 = _Cell("elemOutput")
                                                        _stmt_stack[-1].append(value_598)
                                                        value_599 = _Cell(False)
                                                        _stmt_stack[-1].append(value_599)
                                                        value_600 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_598, value_599)
                                                        _stmt_stack[-1].append(value_600)
                                                        local_t2p_l1674_9f13339adc_600 = value_600
                                                        _roots.scopes[-1].append(local_t2p_l1674_9f13339adc_600)
                                                    with _roots.heap.statement_context:
                                                        value_602 = local_t2p_l1673_422f307572_596
                                                        value_603 = _Cell(value_602)
                                                        _stmt_stack[-1].append(value_603)
                                                        value_604 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                                                        _stmt_stack[-1].append(value_604)
                                                        value_605 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_605)
                                                        value_606 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_606)
                                                        value_607 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                                                        _stmt_stack[-1].append(value_607)
                                                        value_608 = _Cell(True)
                                                        _stmt_stack[-1].append(value_608)
                                                        value_609 = _Cell(True)
                                                        _stmt_stack[-1].append(value_609)
                                                        def value_610():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_610()
                                                            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                                                        value_611 = _roots.keep(value_610())
                                                        value_612 = _Cell(value_611)
                                                        _stmt_stack[-1].append(value_612)
                                                        value_613 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_604, value_605, value_606, value_607, value_608, value_609, value_612)
                                                        _stmt_stack[-1].append(value_613)
                                                        value_614 = _Cell(value_613)
                                                        _stmt_stack[-1].append(value_614)
                                                        value_615 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_615)
                                                        value_616 = _Cell(value_615)
                                                        _stmt_stack[-1].append(value_616)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_617 = local_t2p_l1631_2c12d76c13_4.get()
                                                                value_618 = _Cell(value_617)
                                                                value_619 = _Vector([value_618], 1)
                                                                local_t2p_l1675_fb8b5f4f14_619 = _roots.bind(_Cell(value_619))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_621 = _roots.keep(local_t2p_l1675_fb8b5f4f14_619)
                                                            value_622 = value_621
                                                        value_623 = _Cell(value_622)
                                                        _stmt_stack[-1].append(value_623)
                                                        value_624 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_624)
                                                        value_625 = _Cell(True)
                                                        _stmt_stack[-1].append(value_625)
                                                        value_626 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_614, value_616, value_623, value_624, value_625)
                                                        _stmt_stack[-1].append(value_626)
                                                        value_627 = _Cell(value_626)
                                                        _stmt_stack[-1].append(value_627)
                                                        value_628 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_603, value_627)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_629 = local_t2p_l1630_53c0918757_3.get()
                                                                local_t2p_l1676_cd24b91367_629 = value_629
                                                                _roots.scopes[-1].append(local_t2p_l1676_cd24b91367_629)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_631 = local_t2p_l1676_cd24b91367_629
                                                                value_632 = _Cell(value_631)
                                                                _stmt_stack[-1].append(value_632)
                                                                value_633 = "write"
                                                                value_634 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_633,))
                                                                _stmt_stack[-1].append(value_634)
                                                                value_635 = _Cell(value_634)
                                                                _stmt_stack[-1].append(value_635)
                                                                value_636 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_632, value_635)
                                                                _stmt_stack[-1].append(value_636)
                                                                local_t2p_l1677_ab66f141b7_636 = value_636
                                                                _roots.scopes[-1].append(local_t2p_l1677_ab66f141b7_636)
                                                            with _roots.heap.statement_context:
                                                                value_638 = local_t2p_l1676_cd24b91367_629
                                                                value_639 = _Cell(value_638)
                                                                _stmt_stack[-1].append(value_639)
                                                                value_640 = local_t2p_l1677_ab66f141b7_636
                                                                value_641 = _Cell(value_640)
                                                                _stmt_stack[-1].append(value_641)
                                                                value_642 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_639, value_641)
                                                                _stmt_stack[-1].append(value_642)
                                                                local_t2p_l1678_c6eacc41ab_642 = value_642
                                                                _roots.scopes[-1].append(local_t2p_l1678_c6eacc41ab_642)
                                                            value_644 = local_t2p_l1678_c6eacc41ab_642
                                                            value_645 = _Cell(value_644)
                                                            _stmt_stack[-1].append(value_645)
                                                            value_646 = local_t2p_l1676_cd24b91367_629
                                                            value_647 = _Cell(value_646)
                                                            _stmt_stack[-1].append(value_647)
                                                            value_648 = local_t2p_l1677_ab66f141b7_636
                                                            value_649 = _Cell(value_648)
                                                            _stmt_stack[-1].append(value_649)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_650 = "const "
                                                                    value_651 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_650,))
                                                                    _stmt_stack[-1].append(value_651)
                                                                    value_652 = _Cell(value_651)
                                                                    _stmt_stack[-1].append(value_652)
                                                                    value_653 = local_t2p_l1673_422f307572_596
                                                                    value_654 = _Cell(value_653)
                                                                    _stmt_stack[-1].append(value_654)
                                                                    value_655 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_654)
                                                                    _stmt_stack[-1].append(value_655)
                                                                    value_656 = _Cell(value_655)
                                                                    _stmt_stack[-1].append(value_656)
                                                                    value_657 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_656)
                                                                    _stmt_stack[-1].append(value_657)
                                                                    value_658 = _Cell(value_657)
                                                                    _stmt_stack[-1].append(value_658)
                                                                    value_659 = " = "
                                                                    value_660 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_659,))
                                                                    _stmt_stack[-1].append(value_660)
                                                                    value_661 = _Cell(value_660)
                                                                    _stmt_stack[-1].append(value_661)
                                                                    value_662 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_658, value_661)
                                                                    _stmt_stack[-1].append(value_662)
                                                                    value_663 = _Cell(value_662)
                                                                    _stmt_stack[-1].append(value_663)
                                                                    value_664 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_652, value_663)
                                                                    _stmt_stack[-1].append(value_664)
                                                                    value_665 = _Cell(value_664)
                                                                    _stmt_stack[-1].append(value_665)
                                                                    value_666 = local_t2p_l1633_6d1d37446e_6.get()
                                                                    _stmt_stack[-1].append(value_666)
                                                                    value_667 = _Cell(value_666)
                                                                    _stmt_stack[-1].append(value_667)
                                                                    value_668 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_667)
                                                                    _stmt_stack[-1].append(value_668)
                                                                    value_669 = _Cell(value_668)
                                                                    _stmt_stack[-1].append(value_669)
                                                                    value_670 = "["
                                                                    value_671 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_670,))
                                                                    _stmt_stack[-1].append(value_671)
                                                                    value_672 = _Cell(value_671)
                                                                    _stmt_stack[-1].append(value_672)
                                                                    value_673 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_669, value_672)
                                                                    _stmt_stack[-1].append(value_673)
                                                                    value_674 = _Cell(value_673)
                                                                    _stmt_stack[-1].append(value_674)
                                                                    value_675 = local_t2p_l1659_bbf23fe095_384.get()
                                                                    _stmt_stack[-1].append(value_675)
                                                                    value_676 = _Cell(value_675)
                                                                    _stmt_stack[-1].append(value_676)
                                                                    value_677 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_676)
                                                                    _stmt_stack[-1].append(value_677)
                                                                    value_678 = _Cell(value_677)
                                                                    _stmt_stack[-1].append(value_678)
                                                                    value_679 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_678)
                                                                    _stmt_stack[-1].append(value_679)
                                                                    value_680 = _Cell(value_679)
                                                                    _stmt_stack[-1].append(value_680)
                                                                    value_681 = "];"
                                                                    value_682 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_681,))
                                                                    _stmt_stack[-1].append(value_682)
                                                                    value_683 = _Cell(value_682)
                                                                    _stmt_stack[-1].append(value_683)
                                                                    value_684 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_680, value_683)
                                                                    _stmt_stack[-1].append(value_684)
                                                                    value_685 = _Cell(value_684)
                                                                    _stmt_stack[-1].append(value_685)
                                                                    value_686 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_674, value_685)
                                                                    _stmt_stack[-1].append(value_686)
                                                                    value_687 = _Cell(value_686)
                                                                    _stmt_stack[-1].append(value_687)
                                                                    value_688 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_665, value_687)
                                                                    _stmt_stack[-1].append(value_688)
                                                                    value_689 = _Cell(value_688)
                                                                    _stmt_stack[-1].append(value_689)
                                                                    value_690 = _roots.keep(_Vector([value_689], 1))
                                                                    local_t2p_l1679_46fe852cfd_690 = _roots.bind(_Cell(value_690))
                                                                value_692 = _roots.keep(local_t2p_l1679_46fe852cfd_690)
                                                                value_693 = value_692
                                                            value_694 = _Cell(value_693)
                                                            _stmt_stack[-1].append(value_694)
                                                            value_695 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_645, value_647, value_649, value_694)
                                                            _stmt_stack[-1].append(value_695)
                                                            value_696 = value_695
                                                    with _roots.heap.statement_context:
                                                        value_697 = local_t2p_l1674_9f13339adc_600
                                                        value_698 = _Cell(value_697)
                                                        _stmt_stack[-1].append(value_698)
                                                        value_699 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                                                        _stmt_stack[-1].append(value_699)
                                                        value_700 = _Cell("compileChild")
                                                        _stmt_stack[-1].append(value_700)
                                                        value_701 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_701)
                                                        value_702 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                                                        _stmt_stack[-1].append(value_702)
                                                        value_703 = _Cell(True)
                                                        _stmt_stack[-1].append(value_703)
                                                        value_704 = _Cell(True)
                                                        _stmt_stack[-1].append(value_704)
                                                        def value_705():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_705()
                                                            return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                                                        value_706 = _roots.keep(value_705())
                                                        value_707 = _Cell(value_706)
                                                        _stmt_stack[-1].append(value_707)
                                                        value_708 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_699, value_700, value_701, value_702, value_703, value_704, value_707)
                                                        _stmt_stack[-1].append(value_708)
                                                        value_709 = _Cell(value_708)
                                                        _stmt_stack[-1].append(value_709)
                                                        value_710 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_710)
                                                        value_711 = _Cell(value_710)
                                                        _stmt_stack[-1].append(value_711)
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.statement_context:
                                                                value_712 = local_t2p_l1630_53c0918757_3.get()
                                                                _stmt_stack[-1].append(value_712)
                                                                value_713 = _Cell(value_712)
                                                                _stmt_stack[-1].append(value_713)
                                                                value_714 = local_t2p_l1631_2c12d76c13_4.get()
                                                                _stmt_stack[-1].append(value_714)
                                                                value_715 = _Cell(value_714)
                                                                _stmt_stack[-1].append(value_715)
                                                                value_716 = local_t2p_l1660_fd26f1426b_415.get()
                                                                _stmt_stack[-1].append(value_716)
                                                                value_717 = _Cell(value_716)
                                                                _stmt_stack[-1].append(value_717)
                                                                value_718 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_717)
                                                                _stmt_stack[-1].append(value_718)
                                                                value_719 = _Cell(value_718)
                                                                _stmt_stack[-1].append(value_719)
                                                                value_720 = local_t2p_l1673_422f307572_596
                                                                value_721 = _Cell(value_720)
                                                                _stmt_stack[-1].append(value_721)
                                                                value_722 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_721)
                                                                _stmt_stack[-1].append(value_722)
                                                                value_723 = _Cell(value_722)
                                                                _stmt_stack[-1].append(value_723)
                                                                value_724 = _roots.keep(_Vector([value_713, value_715, value_719, value_723], 4))
                                                                local_t2p_l1680_abe991f14e_724 = _roots.bind(_Cell(value_724))
                                                            value_726 = _roots.keep(local_t2p_l1680_abe991f14e_724)
                                                            value_727 = value_726
                                                        value_728 = _Cell(value_727)
                                                        _stmt_stack[-1].append(value_728)
                                                        value_729 = _Cell("compileChild")
                                                        _stmt_stack[-1].append(value_729)
                                                        value_730 = _Cell(True)
                                                        _stmt_stack[-1].append(value_730)
                                                        value_731 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_709, value_711, value_728, value_729, value_730)
                                                        _stmt_stack[-1].append(value_731)
                                                        value_732 = _Cell(value_731)
                                                        _stmt_stack[-1].append(value_732)
                                                        value_733 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_698, value_732)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_734 = local_t2p_l1630_53c0918757_3.get()
                                                                local_t2p_l1681_d4ba3146b3_734 = value_734
                                                                _roots.scopes[-1].append(local_t2p_l1681_d4ba3146b3_734)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_736 = local_t2p_l1681_d4ba3146b3_734
                                                                value_737 = _Cell(value_736)
                                                                _stmt_stack[-1].append(value_737)
                                                                value_738 = "write"
                                                                value_739 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_738,))
                                                                _stmt_stack[-1].append(value_739)
                                                                value_740 = _Cell(value_739)
                                                                _stmt_stack[-1].append(value_740)
                                                                value_741 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_737, value_740)
                                                                _stmt_stack[-1].append(value_741)
                                                                local_t2p_l1682_9317f877b3_741 = value_741
                                                                _roots.scopes[-1].append(local_t2p_l1682_9317f877b3_741)
                                                            with _roots.heap.statement_context:
                                                                value_743 = local_t2p_l1681_d4ba3146b3_734
                                                                value_744 = _Cell(value_743)
                                                                _stmt_stack[-1].append(value_744)
                                                                value_745 = local_t2p_l1682_9317f877b3_741
                                                                value_746 = _Cell(value_745)
                                                                _stmt_stack[-1].append(value_746)
                                                                value_747 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_744, value_746)
                                                                _stmt_stack[-1].append(value_747)
                                                                local_t2p_l1683_417405a233_747 = value_747
                                                                _roots.scopes[-1].append(local_t2p_l1683_417405a233_747)
                                                            value_749 = local_t2p_l1683_417405a233_747
                                                            value_750 = _Cell(value_749)
                                                            _stmt_stack[-1].append(value_750)
                                                            value_751 = local_t2p_l1681_d4ba3146b3_734
                                                            value_752 = _Cell(value_751)
                                                            _stmt_stack[-1].append(value_752)
                                                            value_753 = local_t2p_l1682_9317f877b3_741
                                                            value_754 = _Cell(value_753)
                                                            _stmt_stack[-1].append(value_754)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_755 = ""
                                                                    value_756 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_755,))
                                                                    _stmt_stack[-1].append(value_756)
                                                                    value_757 = _Cell(value_756)
                                                                    _stmt_stack[-1].append(value_757)
                                                                    value_758 = local_t2p_l1639_87f990c5d2_30.get()
                                                                    _stmt_stack[-1].append(value_758)
                                                                    value_759 = _Cell(value_758)
                                                                    _stmt_stack[-1].append(value_759)
                                                                    value_760 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_759)
                                                                    _stmt_stack[-1].append(value_760)
                                                                    value_761 = _Cell(value_760)
                                                                    _stmt_stack[-1].append(value_761)
                                                                    value_762 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_761)
                                                                    _stmt_stack[-1].append(value_762)
                                                                    value_763 = _Cell(value_762)
                                                                    _stmt_stack[-1].append(value_763)
                                                                    value_764 = "["
                                                                    value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_764,))
                                                                    _stmt_stack[-1].append(value_765)
                                                                    value_766 = _Cell(value_765)
                                                                    _stmt_stack[-1].append(value_766)
                                                                    value_767 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_763, value_766)
                                                                    _stmt_stack[-1].append(value_767)
                                                                    value_768 = _Cell(value_767)
                                                                    _stmt_stack[-1].append(value_768)
                                                                    value_769 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_757, value_768)
                                                                    _stmt_stack[-1].append(value_769)
                                                                    value_770 = _Cell(value_769)
                                                                    _stmt_stack[-1].append(value_770)
                                                                    value_771 = local_t2p_l1659_bbf23fe095_384.get()
                                                                    _stmt_stack[-1].append(value_771)
                                                                    value_772 = _Cell(value_771)
                                                                    _stmt_stack[-1].append(value_772)
                                                                    value_773 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_772)
                                                                    _stmt_stack[-1].append(value_773)
                                                                    value_774 = _Cell(value_773)
                                                                    _stmt_stack[-1].append(value_774)
                                                                    value_775 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_774)
                                                                    _stmt_stack[-1].append(value_775)
                                                                    value_776 = _Cell(value_775)
                                                                    _stmt_stack[-1].append(value_776)
                                                                    value_777 = "] = "
                                                                    value_778 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_777,))
                                                                    _stmt_stack[-1].append(value_778)
                                                                    value_779 = _Cell(value_778)
                                                                    _stmt_stack[-1].append(value_779)
                                                                    value_780 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_776, value_779)
                                                                    _stmt_stack[-1].append(value_780)
                                                                    value_781 = _Cell(value_780)
                                                                    _stmt_stack[-1].append(value_781)
                                                                    value_782 = local_t2p_l1674_9f13339adc_600
                                                                    value_783 = _Cell(value_782)
                                                                    _stmt_stack[-1].append(value_783)
                                                                    value_784 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_783)
                                                                    _stmt_stack[-1].append(value_784)
                                                                    value_785 = _Cell(value_784)
                                                                    _stmt_stack[-1].append(value_785)
                                                                    value_786 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_785)
                                                                    _stmt_stack[-1].append(value_786)
                                                                    value_787 = _Cell(value_786)
                                                                    _stmt_stack[-1].append(value_787)
                                                                    value_788 = ";"
                                                                    value_789 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_788,))
                                                                    _stmt_stack[-1].append(value_789)
                                                                    value_790 = _Cell(value_789)
                                                                    _stmt_stack[-1].append(value_790)
                                                                    value_791 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_787, value_790)
                                                                    _stmt_stack[-1].append(value_791)
                                                                    value_792 = _Cell(value_791)
                                                                    _stmt_stack[-1].append(value_792)
                                                                    value_793 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_781, value_792)
                                                                    _stmt_stack[-1].append(value_793)
                                                                    value_794 = _Cell(value_793)
                                                                    _stmt_stack[-1].append(value_794)
                                                                    value_795 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_770, value_794)
                                                                    _stmt_stack[-1].append(value_795)
                                                                    value_796 = _Cell(value_795)
                                                                    _stmt_stack[-1].append(value_796)
                                                                    value_797 = _roots.keep(_Vector([value_796], 1))
                                                                    local_t2p_l1684_164d789558_797 = _roots.bind(_Cell(value_797))
                                                                value_799 = _roots.keep(local_t2p_l1684_164d789558_797)
                                                                value_800 = value_799
                                                            value_801 = _Cell(value_800)
                                                            _stmt_stack[-1].append(value_801)
                                                            value_802 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_750, value_752, value_754, value_801)
                                                            _stmt_stack[-1].append(value_802)
                                                            value_803 = value_802
                                            value_593()
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_804 = local_t2p_l1659_bbf23fe095_384.get()
                                    _stmt_stack[-1].append(value_804)
                                    value_805 = _Cell(value_804)
                                    _stmt_stack[-1].append(value_805)
                                    value_806 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_805)
                                    _stmt_stack[-1].append(value_806)
                                    local_t2p_l1659_bbf23fe095_384.value = value_806
                                except (_Return, _Thrown) as _stmt_error:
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
                                            value_807 = local_t2p_l1659_bbf23fe095_384.get()
                                            _stmt_stack[-1].append(value_807)
                                            value_808 = _Cell(value_807)
                                            _stmt_stack[-1].append(value_808)
                                            value_809 = _Cell("i")
                                            _stmt_stack[-1].append(value_809)
                                            value_810 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_808, value_809)
                                            _stmt_stack[-1].append(value_810)
                                            value_811 = _Cell(value_810)
                                            _stmt_stack[-1].append(value_811)
                                            value_812 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsToNumeric_155641____364f041e44(state, value_811)
                                            _stmt_stack[-1].append(value_812)
                                            local_t2p_l1685_791d5f4095_812 = value_812
                                            _roots.scopes[-1].append(local_t2p_l1685_791d5f4095_812)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_814 = local_t2p_l1685_791d5f4095_812
                                            value_815 = _Cell(value_814)
                                            _stmt_stack[-1].append(value_815)
                                            value_816 = _Cell(1.0)
                                            _stmt_stack[-1].append(value_816)
                                            value_817 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsNumericStep_156836____94fb08fec5(state, value_815, value_816)
                                            _stmt_stack[-1].append(value_817)
                                            local_t2p_l1686_fc54688f4c_817 = value_817
                                            _roots.scopes[-1].append(local_t2p_l1686_fc54688f4c_817)
                                        except (_Return, _Thrown) as _stmt_error:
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
                                            value_819 = local_t2p_l1659_bbf23fe095_384.get()
                                            _stmt_stack[-1].append(value_819)
                                            value_820 = _Cell(value_819)
                                            _stmt_stack[-1].append(value_820)
                                            value_821 = local_t2p_l1686_fc54688f4c_817
                                            value_822 = _Cell(value_821)
                                            _stmt_stack[-1].append(value_822)
                                            value_823 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_820, value_822)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_824 = local_t2p_l1685_791d5f4095_812
                                        value_825 = value_824
                                except (_Return, _Thrown) as _stmt_error:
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
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                value_826 = local_t2p_l1636_4c9d6a5726_18
                value_827 = _Cell(value_826)
                _stmt_stack[-1].append(value_827)
                value_828 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_827)
                _stmt_stack[-1].append(value_828)
                value_829 = _Cell(value_828)
                _stmt_stack[-1].append(value_829)
                value_830 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_829)
                if value_830:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_831 = _Cell("iVar")
                            _stmt_stack[-1].append(value_831)
                            value_832 = _Cell(False)
                            _stmt_stack[-1].append(value_832)
                            value_833 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_831, value_832)
                            _stmt_stack[-1].append(value_833)
                            local_t2p_l1687_333aa36c35_833 = value_833
                            _roots.scopes[-1].append(local_t2p_l1687_333aa36c35_833)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_835 = _Cell("elemVar")
                            _stmt_stack[-1].append(value_835)
                            value_836 = _Cell(False)
                            _stmt_stack[-1].append(value_836)
                            value_837 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_835, value_836)
                            _stmt_stack[-1].append(value_837)
                            local_t2p_l1688_0a5879c86c_837 = value_837
                            _roots.scopes[-1].append(local_t2p_l1688_0a5879c86c_837)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_839 = local_t2p_l1687_333aa36c35_833
                            value_840 = _Cell(value_839)
                            _stmt_stack[-1].append(value_840)
                            value_841 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_841)
                            value_842 = _Cell("newVar")
                            _stmt_stack[-1].append(value_842)
                            value_843 = _Cell(1.0)
                            _stmt_stack[-1].append(value_843)
                            value_844 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_844)
                            value_845 = _Cell(True)
                            _stmt_stack[-1].append(value_845)
                            value_846 = _Cell(True)
                            _stmt_stack[-1].append(value_846)
                            def value_847():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_847()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_848 = _roots.keep(value_847())
                            value_849 = _Cell(value_848)
                            _stmt_stack[-1].append(value_849)
                            value_850 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_841, value_842, value_843, value_844, value_845, value_846, value_849)
                            _stmt_stack[-1].append(value_850)
                            value_851 = _Cell(value_850)
                            _stmt_stack[-1].append(value_851)
                            value_852 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_852)
                            value_853 = _Cell(value_852)
                            _stmt_stack[-1].append(value_853)
                            with _roots.heap.scope_context:
                                try:
                                    value_854 = local_t2p_l1631_2c12d76c13_4.get()
                                    value_855 = _Cell(value_854)
                                    value_856 = _Vector([value_855], 1)
                                    local_t2p_l1689_c3f853fbdd_856 = _roots.bind(_Cell(value_856))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_858 = _roots.keep(local_t2p_l1689_c3f853fbdd_856)
                                value_859 = value_858
                            value_860 = _Cell(value_859)
                            _stmt_stack[-1].append(value_860)
                            value_861 = _Cell("newVar")
                            _stmt_stack[-1].append(value_861)
                            value_862 = _Cell(True)
                            _stmt_stack[-1].append(value_862)
                            value_863 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_851, value_853, value_860, value_861, value_862)
                            _stmt_stack[-1].append(value_863)
                            value_864 = _Cell(value_863)
                            _stmt_stack[-1].append(value_864)
                            value_865 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_840, value_864)
                        except (_Return, _Thrown) as _stmt_error:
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
                            value_866 = local_t2p_l1688_0a5879c86c_837
                            value_867 = _Cell(value_866)
                            _stmt_stack[-1].append(value_867)
                            value_868 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                            _stmt_stack[-1].append(value_868)
                            value_869 = _Cell("newVar")
                            _stmt_stack[-1].append(value_869)
                            value_870 = _Cell(1.0)
                            _stmt_stack[-1].append(value_870)
                            value_871 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                            _stmt_stack[-1].append(value_871)
                            value_872 = _Cell(True)
                            _stmt_stack[-1].append(value_872)
                            value_873 = _Cell(True)
                            _stmt_stack[-1].append(value_873)
                            def value_874():
                                def invoke(argument0, argument1, argument2, argument3):
                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                def clone():
                                    return value_874()
                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                            value_875 = _roots.keep(value_874())
                            value_876 = _Cell(value_875)
                            _stmt_stack[-1].append(value_876)
                            value_877 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_868, value_869, value_870, value_871, value_872, value_873, value_876)
                            _stmt_stack[-1].append(value_877)
                            value_878 = _Cell(value_877)
                            _stmt_stack[-1].append(value_878)
                            value_879 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                            _stmt_stack[-1].append(value_879)
                            value_880 = _Cell(value_879)
                            _stmt_stack[-1].append(value_880)
                            with _roots.heap.scope_context:
                                try:
                                    value_881 = local_t2p_l1631_2c12d76c13_4.get()
                                    value_882 = _Cell(value_881)
                                    value_883 = _Vector([value_882], 1)
                                    local_t2p_l1690_235914cbbd_883 = _roots.bind(_Cell(value_883))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_885 = _roots.keep(local_t2p_l1690_235914cbbd_883)
                                value_886 = value_885
                            value_887 = _Cell(value_886)
                            _stmt_stack[-1].append(value_887)
                            value_888 = _Cell("newVar")
                            _stmt_stack[-1].append(value_888)
                            value_889 = _Cell(True)
                            _stmt_stack[-1].append(value_889)
                            value_890 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_878, value_880, value_887, value_888, value_889)
                            _stmt_stack[-1].append(value_890)
                            value_891 = _Cell(value_890)
                            _stmt_stack[-1].append(value_891)
                            value_892 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_867, value_891)
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_893 = local_t2p_l1630_53c0918757_3.get()
                                    local_t2p_l1691_5103abea50_893 = value_893
                                    _roots.scopes[-1].append(local_t2p_l1691_5103abea50_893)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_895 = local_t2p_l1691_5103abea50_893
                                    value_896 = _Cell(value_895)
                                    _stmt_stack[-1].append(value_896)
                                    value_897 = "write"
                                    value_898 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_897,))
                                    _stmt_stack[-1].append(value_898)
                                    value_899 = _Cell(value_898)
                                    _stmt_stack[-1].append(value_899)
                                    value_900 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_896, value_899)
                                    _stmt_stack[-1].append(value_900)
                                    local_t2p_l1692_eda90cdc6e_900 = value_900
                                    _roots.scopes[-1].append(local_t2p_l1692_eda90cdc6e_900)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_902 = local_t2p_l1691_5103abea50_893
                                    value_903 = _Cell(value_902)
                                    _stmt_stack[-1].append(value_903)
                                    value_904 = local_t2p_l1692_eda90cdc6e_900
                                    value_905 = _Cell(value_904)
                                    _stmt_stack[-1].append(value_905)
                                    value_906 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_903, value_905)
                                    _stmt_stack[-1].append(value_906)
                                    local_t2p_l1693_155f42afa1_906 = value_906
                                    _roots.scopes[-1].append(local_t2p_l1693_155f42afa1_906)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_908 = local_t2p_l1693_155f42afa1_906
                                value_909 = _Cell(value_908)
                                _stmt_stack[-1].append(value_909)
                                value_910 = local_t2p_l1691_5103abea50_893
                                value_911 = _Cell(value_910)
                                _stmt_stack[-1].append(value_911)
                                value_912 = local_t2p_l1692_eda90cdc6e_900
                                value_913 = _Cell(value_912)
                                _stmt_stack[-1].append(value_913)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_914 = "for (let "
                                        value_915 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_914,))
                                        _stmt_stack[-1].append(value_915)
                                        value_916 = _Cell(value_915)
                                        _stmt_stack[-1].append(value_916)
                                        value_917 = local_t2p_l1687_333aa36c35_833
                                        value_918 = _Cell(value_917)
                                        _stmt_stack[-1].append(value_918)
                                        value_919 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_918)
                                        _stmt_stack[-1].append(value_919)
                                        value_920 = _Cell(value_919)
                                        _stmt_stack[-1].append(value_920)
                                        value_921 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_920)
                                        _stmt_stack[-1].append(value_921)
                                        value_922 = _Cell(value_921)
                                        _stmt_stack[-1].append(value_922)
                                        value_923 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_916, value_922)
                                        _stmt_stack[-1].append(value_923)
                                        value_924 = _Cell(value_923)
                                        _stmt_stack[-1].append(value_924)
                                        value_925 = " = "
                                        value_926 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_925,))
                                        _stmt_stack[-1].append(value_926)
                                        value_927 = _Cell(value_926)
                                        _stmt_stack[-1].append(value_927)
                                        value_928 = local_t2p_l1635_2082b84d04_14
                                        value_929 = _Cell(value_928)
                                        _stmt_stack[-1].append(value_929)
                                        value_930 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_929)
                                        _stmt_stack[-1].append(value_930)
                                        value_931 = _Cell(value_930)
                                        _stmt_stack[-1].append(value_931)
                                        value_932 = _Cell("length")
                                        _stmt_stack[-1].append(value_932)
                                        value_933 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_931, value_932)
                                        _stmt_stack[-1].append(value_933)
                                        value_934 = _Cell(value_933)
                                        _stmt_stack[-1].append(value_934)
                                        value_935 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_934)
                                        _stmt_stack[-1].append(value_935)
                                        value_936 = _Cell(value_935)
                                        _stmt_stack[-1].append(value_936)
                                        value_937 = "; "
                                        value_938 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_937,))
                                        _stmt_stack[-1].append(value_938)
                                        value_939 = _Cell(value_938)
                                        _stmt_stack[-1].append(value_939)
                                        value_940 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_936, value_939)
                                        _stmt_stack[-1].append(value_940)
                                        value_941 = _Cell(value_940)
                                        _stmt_stack[-1].append(value_941)
                                        value_942 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_927, value_941)
                                        _stmt_stack[-1].append(value_942)
                                        value_943 = _Cell(value_942)
                                        _stmt_stack[-1].append(value_943)
                                        value_944 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_924, value_943)
                                        _stmt_stack[-1].append(value_944)
                                        value_945 = _Cell(value_944)
                                        _stmt_stack[-1].append(value_945)
                                        value_946 = local_t2p_l1687_333aa36c35_833
                                        value_947 = _Cell(value_946)
                                        _stmt_stack[-1].append(value_947)
                                        value_948 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_947)
                                        _stmt_stack[-1].append(value_948)
                                        value_949 = _Cell(value_948)
                                        _stmt_stack[-1].append(value_949)
                                        value_950 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_949)
                                        _stmt_stack[-1].append(value_950)
                                        value_951 = _Cell(value_950)
                                        _stmt_stack[-1].append(value_951)
                                        value_952 = " < "
                                        value_953 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_952,))
                                        _stmt_stack[-1].append(value_953)
                                        value_954 = _Cell(value_953)
                                        _stmt_stack[-1].append(value_954)
                                        value_955 = local_t2p_l1633_6d1d37446e_6.get()
                                        _stmt_stack[-1].append(value_955)
                                        value_956 = _Cell(value_955)
                                        _stmt_stack[-1].append(value_956)
                                        value_957 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_956)
                                        _stmt_stack[-1].append(value_957)
                                        value_958 = _Cell(value_957)
                                        _stmt_stack[-1].append(value_958)
                                        value_959 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_954, value_958)
                                        _stmt_stack[-1].append(value_959)
                                        value_960 = _Cell(value_959)
                                        _stmt_stack[-1].append(value_960)
                                        value_961 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_951, value_960)
                                        _stmt_stack[-1].append(value_961)
                                        value_962 = _Cell(value_961)
                                        _stmt_stack[-1].append(value_962)
                                        value_963 = ".length; "
                                        value_964 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_963,))
                                        _stmt_stack[-1].append(value_964)
                                        value_965 = _Cell(value_964)
                                        _stmt_stack[-1].append(value_965)
                                        value_966 = local_t2p_l1687_333aa36c35_833
                                        value_967 = _Cell(value_966)
                                        _stmt_stack[-1].append(value_967)
                                        value_968 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_967)
                                        _stmt_stack[-1].append(value_968)
                                        value_969 = _Cell(value_968)
                                        _stmt_stack[-1].append(value_969)
                                        value_970 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_969)
                                        _stmt_stack[-1].append(value_970)
                                        value_971 = _Cell(value_970)
                                        _stmt_stack[-1].append(value_971)
                                        value_972 = "++) {"
                                        value_973 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_972,))
                                        _stmt_stack[-1].append(value_973)
                                        value_974 = _Cell(value_973)
                                        _stmt_stack[-1].append(value_974)
                                        value_975 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_971, value_974)
                                        _stmt_stack[-1].append(value_975)
                                        value_976 = _Cell(value_975)
                                        _stmt_stack[-1].append(value_976)
                                        value_977 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_965, value_976)
                                        _stmt_stack[-1].append(value_977)
                                        value_978 = _Cell(value_977)
                                        _stmt_stack[-1].append(value_978)
                                        value_979 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_962, value_978)
                                        _stmt_stack[-1].append(value_979)
                                        value_980 = _Cell(value_979)
                                        _stmt_stack[-1].append(value_980)
                                        value_981 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_945, value_980)
                                        _stmt_stack[-1].append(value_981)
                                        value_982 = _Cell(value_981)
                                        _stmt_stack[-1].append(value_982)
                                        value_983 = _roots.keep(_Vector([value_982], 1))
                                        local_t2p_l1694_652d4f0a7a_983 = _roots.bind(_Cell(value_983))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_985 = _roots.keep(local_t2p_l1694_652d4f0a7a_983)
                                    value_986 = value_985
                                value_987 = _Cell(value_986)
                                _stmt_stack[-1].append(value_987)
                                value_988 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_909, value_911, value_913, value_987)
                                _stmt_stack[-1].append(value_988)
                                value_989 = value_988
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_990 = local_t2p_l1630_53c0918757_3.get()
                                    local_t2p_l1695_0aae7a2891_990 = value_990
                                    _roots.scopes[-1].append(local_t2p_l1695_0aae7a2891_990)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_992 = local_t2p_l1695_0aae7a2891_990
                                    value_993 = _Cell(value_992)
                                    _stmt_stack[-1].append(value_993)
                                    value_994 = "indented"
                                    value_995 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_994,))
                                    _stmt_stack[-1].append(value_995)
                                    value_996 = _Cell(value_995)
                                    _stmt_stack[-1].append(value_996)
                                    value_997 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_993, value_996)
                                    _stmt_stack[-1].append(value_997)
                                    local_t2p_l1696_7c082f9cd6_997 = value_997
                                    _roots.scopes[-1].append(local_t2p_l1696_7c082f9cd6_997)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_999 = local_t2p_l1695_0aae7a2891_990
                                    value_1000 = _Cell(value_999)
                                    _stmt_stack[-1].append(value_1000)
                                    value_1001 = local_t2p_l1696_7c082f9cd6_997
                                    value_1002 = _Cell(value_1001)
                                    _stmt_stack[-1].append(value_1002)
                                    value_1003 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1000, value_1002)
                                    _stmt_stack[-1].append(value_1003)
                                    local_t2p_l1697_c311290fba_1003 = value_1003
                                    _roots.scopes[-1].append(local_t2p_l1697_c311290fba_1003)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1005 = local_t2p_l1697_c311290fba_1003
                                value_1006 = _Cell(value_1005)
                                _stmt_stack[-1].append(value_1006)
                                value_1007 = local_t2p_l1695_0aae7a2891_990
                                value_1008 = _Cell(value_1007)
                                _stmt_stack[-1].append(value_1008)
                                value_1009 = local_t2p_l1696_7c082f9cd6_997
                                value_1010 = _Cell(value_1009)
                                _stmt_stack[-1].append(value_1010)
                                with _roots.heap.scope_context:
                                    _stmt_stack.append([])
                                    try:
                                        value_1011 = _Cell("")
                                        _stmt_stack[-1].append(value_1011)
                                        value_1012 = _Cell(1.0)
                                        _stmt_stack[-1].append(value_1012)
                                        value_1013 = _Cell("(d) => {\n            d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n            const elemOutput = compileChild(d, ctx, rest, elemVar);\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n        }")
                                        _stmt_stack[-1].append(value_1013)
                                        value_1014 = _Cell(False)
                                        _stmt_stack[-1].append(value_1014)
                                        value_1015 = _Cell(True)
                                        _stmt_stack[-1].append(value_1015)
                                        value_1016 = local_t2p_l1631_2c12d76c13_4.get()
                                        _stmt_stack[-1].append(value_1016)
                                        value_1017 = _Cell(value_1016)
                                        _stmt_stack[-1].append(value_1017)
                                        value_1018 = local_t2p_l1633_6d1d37446e_6.get()
                                        _stmt_stack[-1].append(value_1018)
                                        value_1019 = _Cell(value_1018)
                                        _stmt_stack[-1].append(value_1019)
                                        value_1020 = local_t2p_l1636_4c9d6a5726_18
                                        value_1021 = _Cell(value_1020)
                                        _stmt_stack[-1].append(value_1021)
                                        value_1022 = local_t2p_l1639_87f990c5d2_30.get()
                                        _stmt_stack[-1].append(value_1022)
                                        value_1023 = _Cell(value_1022)
                                        _stmt_stack[-1].append(value_1023)
                                        value_1024 = local_t2p_l1687_333aa36c35_833
                                        value_1025 = _Cell(value_1024)
                                        _stmt_stack[-1].append(value_1025)
                                        value_1026 = local_t2p_l1688_0a5879c86c_837
                                        value_1027 = _Cell(value_1026)
                                        _stmt_stack[-1].append(value_1027)
                                        def value_1028(capture0, capture1, capture2, capture3, capture4, capture5):
                                            def invoke(argument6, argument7, argument8, argument9):
                                                return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2(state, capture0, capture1, capture2, capture3, capture4, capture5, _Cell(argument6), _Cell(argument7), _Cell(argument8), _Cell(argument9))
                                            def clone():
                                                value_1029 = capture0.get()
                                                value_1030 = _storage._copy_e18b50ad06c684(value_1029, True)
                                                value_1031 = _Cell(value_1030)
                                                value_1032 = capture1.get()
                                                value_1033 = _storage._copy_e18b50ad06c684(value_1032, True)
                                                value_1034 = _Cell(value_1033)
                                                value_1035 = capture2.get()
                                                value_1036 = _Cell(value_1035)
                                                value_1037 = capture3.get()
                                                value_1038 = _Cell(value_1037)
                                                value_1039 = capture4.get()
                                                value_1040 = _Cell(value_1039)
                                                value_1041 = capture5.get()
                                                value_1042 = _Cell(value_1041)
                                                return value_1028(value_1031, value_1034, value_1036, value_1038, value_1040, value_1042)
                                            return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_38754bd3a2), (state, capture0, capture1, capture2, capture3, capture4, capture5,))
                                        value_1043 = _roots.keep(value_1028(value_1017, value_1019, value_1021, value_1023, value_1025, value_1027))
                                        value_1044 = _Cell(value_1043)
                                        _stmt_stack[-1].append(value_1044)
                                        value_1045 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsSourceCallable_69742____9385e20999(state, value_1011, value_1012, value_1013, value_1014, value_1015, value_1044)
                                        _stmt_stack[-1].append(value_1045)
                                        value_1046 = _Cell(value_1045)
                                        _stmt_stack[-1].append(value_1046)
                                        value_1047 = _roots.keep(_Vector([value_1046], 1))
                                        local_t2p_l1698_874b103f2b_1047 = _roots.bind(_Cell(value_1047))
                                    except (_Return, _Thrown) as _stmt_error:
                                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                            _stmt_stack[-2].append(_stmt_error.value)
                                        raise
                                    finally:
                                        _stmt_stack.pop()
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1049 = _roots.keep(local_t2p_l1698_874b103f2b_1047)
                                    value_1050 = value_1049
                                value_1051 = _Cell(value_1050)
                                _stmt_stack[-1].append(value_1051)
                                value_1052 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1006, value_1008, value_1010, value_1051)
                                _stmt_stack[-1].append(value_1052)
                                value_1053 = value_1052
                        except (_Return, _Thrown) as _stmt_error:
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
                                    value_1054 = local_t2p_l1630_53c0918757_3.get()
                                    local_t2p_l1699_9ba02651eb_1054 = value_1054
                                    _roots.scopes[-1].append(local_t2p_l1699_9ba02651eb_1054)
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                _stmt_stack.append([])
                                try:
                                    value_1056 = local_t2p_l1699_9ba02651eb_1054
                                    value_1057 = _Cell(value_1056)
                                    _stmt_stack[-1].append(value_1057)
                                    value_1058 = "write"
                                    value_1059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1058,))
                                    _stmt_stack[-1].append(value_1059)
                                    value_1060 = _Cell(value_1059)
                                    _stmt_stack[-1].append(value_1060)
                                    value_1061 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1057, value_1060)
                                    _stmt_stack[-1].append(value_1061)
                                    local_t2p_l1700_2c73da1af7_1061 = value_1061
                                    _roots.scopes[-1].append(local_t2p_l1700_2c73da1af7_1061)
                                except (_Return, _Thrown) as _stmt_error:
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
                                    value_1063 = local_t2p_l1699_9ba02651eb_1054
                                    value_1064 = _Cell(value_1063)
                                    _stmt_stack[-1].append(value_1064)
                                    value_1065 = local_t2p_l1700_2c73da1af7_1061
                                    value_1066 = _Cell(value_1065)
                                    _stmt_stack[-1].append(value_1066)
                                    value_1067 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1064, value_1066)
                                    _stmt_stack[-1].append(value_1067)
                                    local_t2p_l1701_d334225e2d_1067 = value_1067
                                    _roots.scopes[-1].append(local_t2p_l1701_d334225e2d_1067)
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_1069 = local_t2p_l1701_d334225e2d_1067
                                value_1070 = _Cell(value_1069)
                                _stmt_stack[-1].append(value_1070)
                                value_1071 = local_t2p_l1699_9ba02651eb_1054
                                value_1072 = _Cell(value_1071)
                                _stmt_stack[-1].append(value_1072)
                                value_1073 = local_t2p_l1700_2c73da1af7_1061
                                value_1074 = _Cell(value_1073)
                                _stmt_stack[-1].append(value_1074)
                                with _roots.heap.scope_context:
                                    try:
                                        value_1075 = "}"
                                        value_1076 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1075,))
                                        value_1077 = _Cell(value_1076)
                                        value_1078 = _Vector([value_1077], 1)
                                        local_t2p_l1702_81478edeba_1078 = _roots.bind(_Cell(value_1078))
                                    finally:
                                        if _stmt_heap.tables:
                                            _stmt_heap.work += 1
                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                _stmt_heap.collect()
                                    value_1080 = _roots.keep(local_t2p_l1702_81478edeba_1078)
                                    value_1081 = value_1080
                                value_1082 = _Cell(value_1081)
                                _stmt_stack[-1].append(value_1082)
                                value_1083 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1070, value_1072, value_1074, value_1082)
                                _stmt_stack[-1].append(value_1083)
                                value_1084 = value_1083
                        except (_Return, _Thrown) as _stmt_error:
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
                value_1085 = local_t2p_l1639_87f990c5d2_30.get()
                _stmt_stack[-1].append(value_1085)
                value_1086 = _Cell(value_1085)
                _stmt_stack[-1].append(value_1086)
                value_1087 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1086)
                _stmt_stack[-1].append(value_1087)
                _roots.operands[0].append(value_1087)
                return value_1087
            except (_Return, _Thrown) as _stmt_error:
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
                value_1088 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_1088)
                return value_1088
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc = False
def fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc(state, local_t2p_l2376_82adad8ebe_0, local_t2p_l2377_fdca215500_1, local_t2p_l2378_e598130898_2, local_t2p_l2379_235b47e7fe_3, local_t2p_l2380_79e4731f5d_4, local_t2p_l2381_bec785af05_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_d79bc5f7d0bd, unit_eb829ee37b31
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_05f7d0acdc = True
    with state._heap.frame(state, (local_t2p_l2376_82adad8ebe_0, local_t2p_l2377_fdca215500_1, local_t2p_l2378_e598130898_2, local_t2p_l2379_235b47e7fe_3, local_t2p_l2380_79e4731f5d_4, local_t2p_l2381_bec785af05_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_7 = local_t2p_l2380_79e4731f5d_4.get()
                        local_t2p_l2382_e4f1ef2514_7 = value_7
                        _roots.scopes[-1].append(local_t2p_l2382_e4f1ef2514_7)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_9 = local_t2p_l2382_e4f1ef2514_7
                    value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_10)
                    value_11 = _storage._equal_e18b50ad06c684(value_9, value_10)
                    if value_11:
                        value_13 = True
                        value_14 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_13,))
                        _stmt_stack[-1].append(value_14)
                        value_12 = value_14
                    else:
                        value_15 = local_t2p_l2382_e4f1ef2514_7
                        value_12 = value_15
                    value_16 = _roots.keep(value_12)
                local_t2p_l2383_20d39dd500_16 = value_16
                _roots.scopes[-1].append(local_t2p_l2383_20d39dd500_16)
            except (_Return, _Thrown) as _stmt_error:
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
                value_18 = local_t2p_l2378_e598130898_2.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l2377_fdca215500_1.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_22 = "z.compile does not support "
                        value_23 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_22,))
                        _stmt_stack[-1].append(value_23)
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = local_t2p_l2379_235b47e7fe_3.get()
                        _stmt_stack[-1].append(value_25)
                        value_26 = _Cell(value_25)
                        _stmt_stack[-1].append(value_26)
                        value_27 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_26)
                        _stmt_stack[-1].append(value_27)
                        value_28 = _Cell(value_27)
                        _stmt_stack[-1].append(value_28)
                        value_29 = "; this schema must use the runtime parser"
                        value_30 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_29,))
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_28, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_24, value_33)
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = _roots.keep(_Vector([value_35], 1))
                        local_t2p_l2384_b454300488_36 = _roots.bind(_Cell(value_36))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_38 = _roots.keep(local_t2p_l2384_b454300488_36)
                    value_39 = value_38
                value_40 = _Cell(value_39)
                _stmt_stack[-1].append(value_40)
                value_41 = local_t2p_l2376_82adad8ebe_0.get()
                _stmt_stack[-1].append(value_41)
                value_42 = _Cell(value_41)
                _stmt_stack[-1].append(value_42)
                value_43 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_42)
                _stmt_stack[-1].append(value_43)
                value_44 = _Cell(value_43)
                _stmt_stack[-1].append(value_44)
                value_45 = local_t2p_l2381_bec785af05_5.get()
                _stmt_stack[-1].append(value_45)
                value_46 = _Cell(value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsSuperConstructValueAt_9_2b37688e2b(state, value_19, value_21, value_40, value_44, value_46)
                _stmt_stack[-1].append(value_47)
                local_t2p_l2377_fdca215500_1.value = value_47
            except (_Return, _Thrown) as _stmt_error:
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
                        value_48 = local_t2p_l2377_fdca215500_1.get()
                        local_t2p_l2385_29702a686e_48 = value_48
                        _roots.scopes[-1].append(local_t2p_l2385_29702a686e_48)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_50 = "name"
                        value_51 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_50,))
                        local_t2p_l2386_da0dc383be_51 = value_51
                        _roots.scopes[-1].append(local_t2p_l2386_da0dc383be_51)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_53 = "ZodCompileUnsupportedError"
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                            local_t2p_l2387_6edb331aa4_54 = value_54
                            _roots.scopes[-1].append(local_t2p_l2387_6edb331aa4_54)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_56 = local_t2p_l2385_29702a686e_48
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l2386_da0dc383be_51
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l2387_6edb331aa4_54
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
                        value_64 = local_t2p_l2387_6edb331aa4_54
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
                    try:
                        value_67 = local_t2p_l2377_fdca215500_1.get()
                        local_t2p_l2388_ad22449c8c_67 = value_67
                        _roots.scopes[-1].append(local_t2p_l2388_ad22449c8c_67)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    try:
                        value_69 = "islandable"
                        value_70 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_69,))
                        local_t2p_l2389_f3d10a2b0c_70 = value_70
                        _roots.scopes[-1].append(local_t2p_l2389_f3d10a2b0c_70)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.scope_context:
                        try:
                            value_72 = local_t2p_l2383_20d39dd500_16
                            local_t2p_l2390_aae3da418d_72 = value_72
                            _roots.scopes[-1].append(local_t2p_l2390_aae3da418d_72)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_74 = local_t2p_l2388_ad22449c8c_67
                            value_75 = _Cell(value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = local_t2p_l2389_f3d10a2b0c_70
                            value_77 = _Cell(value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = local_t2p_l2390_aae3da418d_72
                            value_79 = _Cell(value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(True)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsSetKeyMode_350822____ffe83925bb(state, value_75, value_77, value_79, value_80)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_82 = local_t2p_l2390_aae3da418d_72
                        value_83 = value_82
                    value_84 = _roots.keep(value_83)
            except (_Return, _Thrown) as _stmt_error:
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
                value_85 = local_t2p_l2377_fdca215500_1.get()
                _roots.operands[0].append(value_85)
                return value_85
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226 = False
def fn____npm_cache_packages_e149b34141797f1bdf_973f78d226(state, local_t2p_l2628_bf5bed9e6d_0, local_t2p_l2629_622a57bfde_1, local_t2p_l2630_9eb1e8ccca_2, local_t2p_l2631_8bbb6d3601_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_973f78d226"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226, unit_b0a1f694f5e0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_973f78d226 = True
    with state._heap.frame(state, (local_t2p_l2628_bf5bed9e6d_0, local_t2p_l2629_622a57bfde_1, local_t2p_l2630_9eb1e8ccca_2, local_t2p_l2631_8bbb6d3601_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2629_622a57bfde_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2631_8bbb6d3601_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2628_bf5bed9e6d_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2631_8bbb6d3601_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2631_8bbb6d3601_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2631_8bbb6d3601_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2631_8bbb6d3601_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_d7850ecb7c(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12(state, local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e2ac4b6b12 = True
    with state._heap.frame(state, (local_t2p_l2808_bf6e59b581_0, local_t2p_l2809_0debf99127_1, local_t2p_l2810_ed32808df7_2, local_t2p_l2811_8f06773cca_3, local_t2p_l2812_10c0989933_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_6 = local_t2p_l2812_10c0989933_4.get()
                        local_t2p_l2813_0e06b263a7_6 = value_6
                        _roots.scopes[-1].append(local_t2p_l2813_0e06b263a7_6)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_8 = local_t2p_l2813_0e06b263a7_6
                        value_9 = _Cell(value_8)
                        _stmt_stack[-1].append(value_9)
                        value_10 = "write"
                        value_11 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_10,))
                        _stmt_stack[-1].append(value_11)
                        value_12 = _Cell(value_11)
                        _stmt_stack[-1].append(value_12)
                        value_13 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_9, value_12)
                        _stmt_stack[-1].append(value_13)
                        local_t2p_l2814_3423e72b97_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2814_3423e72b97_13)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_15 = local_t2p_l2813_0e06b263a7_6
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = local_t2p_l2814_3423e72b97_13
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_16, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l2815_762c15c3b1_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l2815_762c15c3b1_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_21 = local_t2p_l2815_762c15c3b1_19
                    value_22 = _Cell(value_21)
                    _stmt_stack[-1].append(value_22)
                    value_23 = local_t2p_l2813_0e06b263a7_6
                    value_24 = _Cell(value_23)
                    _stmt_stack[-1].append(value_24)
                    value_25 = local_t2p_l2814_3423e72b97_13
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_27 = "if ("
                            value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_27,))
                            _stmt_stack[-1].append(value_28)
                            value_29 = _Cell(value_28)
                            _stmt_stack[-1].append(value_29)
                            value_30 = local_t2p_l2808_bf6e59b581_0.get()
                            _stmt_stack[-1].append(value_30)
                            value_31 = _Cell(value_30)
                            _stmt_stack[-1].append(value_31)
                            value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_33)
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = ") return INVALID;"
                            value_37 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_36,))
                            _stmt_stack[-1].append(value_37)
                            value_38 = _Cell(value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = _Cell(value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_29, value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = _roots.keep(_Vector([value_42], 1))
                            local_t2p_l2816_2b9d7cce37_43 = _roots.bind(_Cell(value_43))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_45 = _roots.keep(local_t2p_l2816_2b9d7cce37_43)
                        value_46 = value_45
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_22, value_24, value_26, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_49 = value_48
            except (_Return, _Thrown) as _stmt_error:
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
                value_50 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_50)
                return value_50
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13(state, local_t2p_l2822_87e959a3f5_0, local_t2p_l2823_0fa3890b04_1, local_t2p_l2824_d54d396d1b_2, local_t2p_l2825_7f01bf7a72_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13, unit_b33c606c9e38, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c8735e9c13 = True
    with state._heap.frame(state, (local_t2p_l2822_87e959a3f5_0, local_t2p_l2823_0fa3890b04_1, local_t2p_l2824_d54d396d1b_2, local_t2p_l2825_7f01bf7a72_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2823_0fa3890b04_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2825_7f01bf7a72_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2822_87e959a3f5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2825_7f01bf7a72_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_0d7a01ac35(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1 = False
def fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1(state, local_t2p_l2843_3e13e3fdcc_0, local_t2p_l2844_52f5119ac8_1, local_t2p_l2845_44f7e27253_2, local_t2p_l2846_5d05969dbe_3, local_t2p_l2847_1a874daf27_4, local_t2p_l2848_528ff7f745_5, local_t2p_l2849_08d6962231_6, local_t2p_l2850_d0c9530586_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1, unit_232313f05355, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2ba3898be1 = True
    with state._heap.frame(state, (local_t2p_l2843_3e13e3fdcc_0, local_t2p_l2844_52f5119ac8_1, local_t2p_l2845_44f7e27253_2, local_t2p_l2846_5d05969dbe_3, local_t2p_l2847_1a874daf27_4, local_t2p_l2848_528ff7f745_5, local_t2p_l2849_08d6962231_6, local_t2p_l2850_d0c9530586_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_9 = _Cell("valVar")
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(False)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_9, value_10)
                _stmt_stack[-1].append(value_11)
                local_t2p_l2851_bdb525e834_11 = value_11
                _roots.scopes[-1].append(local_t2p_l2851_bdb525e834_11)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_13 = local_t2p_l2850_d0c9530586_7.get()
                        local_t2p_l2852_530140f03a_13 = value_13
                        _roots.scopes[-1].append(local_t2p_l2852_530140f03a_13)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_15 = local_t2p_l2852_530140f03a_13
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = "write"
                        value_18 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_17,))
                        _stmt_stack[-1].append(value_18)
                        value_19 = _Cell(value_18)
                        _stmt_stack[-1].append(value_19)
                        value_20 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_16, value_19)
                        _stmt_stack[-1].append(value_20)
                        local_t2p_l2853_07ca7b0b3b_20 = value_20
                        _roots.scopes[-1].append(local_t2p_l2853_07ca7b0b3b_20)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_22 = local_t2p_l2852_530140f03a_13
                        value_23 = _Cell(value_22)
                        _stmt_stack[-1].append(value_23)
                        value_24 = local_t2p_l2853_07ca7b0b3b_20
                        value_25 = _Cell(value_24)
                        _stmt_stack[-1].append(value_25)
                        value_26 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_23, value_25)
                        _stmt_stack[-1].append(value_26)
                        local_t2p_l2854_057b14c808_26 = value_26
                        _roots.scopes[-1].append(local_t2p_l2854_057b14c808_26)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_28 = local_t2p_l2854_057b14c808_26
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    value_30 = local_t2p_l2852_530140f03a_13
                    value_31 = _Cell(value_30)
                    _stmt_stack[-1].append(value_31)
                    value_32 = local_t2p_l2853_07ca7b0b3b_20
                    value_33 = _Cell(value_32)
                    _stmt_stack[-1].append(value_33)
                    with _roots.heap.scope_context:
                        try:
                            value_34 = "if (k === \"__proto__\") continue;"
                            value_35 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_34,))
                            value_36 = _Cell(value_35)
                            value_37 = _Vector([value_36], 1)
                            local_t2p_l2855_6f52219a3d_37 = _roots.bind(_Cell(value_37))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_39 = _roots.keep(local_t2p_l2855_6f52219a3d_37)
                        value_40 = value_39
                    value_41 = _Cell(value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_29, value_31, value_33, value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = value_42
            except (_Return, _Thrown) as _stmt_error:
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
                value_44 = local_t2p_l2846_5d05969dbe_3.get()
                _stmt_stack[-1].append(value_44)
                value_45 = _Cell(value_44)
                _stmt_stack[-1].append(value_45)
                value_46 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_45)
                _stmt_stack[-1].append(value_46)
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_47)
                if value_48:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_49 = local_t2p_l2850_d0c9530586_7.get()
                                local_t2p_l2856_5d0ed34e59_49 = value_49
                                _roots.scopes[-1].append(local_t2p_l2856_5d0ed34e59_49)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_51 = local_t2p_l2856_5d0ed34e59_49
                                value_52 = _Cell(value_51)
                                _stmt_stack[-1].append(value_52)
                                value_53 = "write"
                                value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                                _stmt_stack[-1].append(value_54)
                                value_55 = _Cell(value_54)
                                _stmt_stack[-1].append(value_55)
                                value_56 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_52, value_55)
                                _stmt_stack[-1].append(value_56)
                                local_t2p_l2857_f78e45654b_56 = value_56
                                _roots.scopes[-1].append(local_t2p_l2857_f78e45654b_56)
                            except (_Return, _Thrown) as _stmt_error:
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
                                value_58 = local_t2p_l2856_5d0ed34e59_49
                                value_59 = _Cell(value_58)
                                _stmt_stack[-1].append(value_59)
                                value_60 = local_t2p_l2857_f78e45654b_56
                                value_61 = _Cell(value_60)
                                _stmt_stack[-1].append(value_61)
                                value_62 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_59, value_61)
                                _stmt_stack[-1].append(value_62)
                                local_t2p_l2858_a5ea0523f1_62 = value_62
                                _roots.scopes[-1].append(local_t2p_l2858_a5ea0523f1_62)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_64 = local_t2p_l2858_a5ea0523f1_62
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = local_t2p_l2856_5d0ed34e59_49
                            value_67 = _Cell(value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = local_t2p_l2857_f78e45654b_56
                            value_69 = _Cell(value_68)
                            _stmt_stack[-1].append(value_69)
                            with _roots.heap.scope_context:
                                _stmt_stack.append([])
                                try:
                                    value_70 = "if ("
                                    value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                    _stmt_stack[-1].append(value_71)
                                    value_72 = _Cell(value_71)
                                    _stmt_stack[-1].append(value_72)
                                    value_73 = local_t2p_l2846_5d05969dbe_3.get()
                                    _stmt_stack[-1].append(value_73)
                                    value_74 = _Cell(value_73)
                                    _stmt_stack[-1].append(value_74)
                                    value_75 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_74)
                                    _stmt_stack[-1].append(value_75)
                                    value_76 = _Cell(value_75)
                                    _stmt_stack[-1].append(value_76)
                                    value_77 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_76)
                                    _stmt_stack[-1].append(value_77)
                                    value_78 = _Cell(value_77)
                                    _stmt_stack[-1].append(value_78)
                                    value_79 = ".has(k)) continue;"
                                    value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                                    _stmt_stack[-1].append(value_80)
                                    value_81 = _Cell(value_80)
                                    _stmt_stack[-1].append(value_81)
                                    value_82 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_81)
                                    _stmt_stack[-1].append(value_82)
                                    value_83 = _Cell(value_82)
                                    _stmt_stack[-1].append(value_83)
                                    value_84 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_72, value_83)
                                    _stmt_stack[-1].append(value_84)
                                    value_85 = _Cell(value_84)
                                    _stmt_stack[-1].append(value_85)
                                    value_86 = _roots.keep(_Vector([value_85], 1))
                                    local_t2p_l2859_3c82ec4b61_86 = _roots.bind(_Cell(value_86))
                                except (_Return, _Thrown) as _stmt_error:
                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                        _stmt_stack[-2].append(_stmt_error.value)
                                    raise
                                finally:
                                    _stmt_stack.pop()
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_88 = _roots.keep(local_t2p_l2859_3c82ec4b61_86)
                                value_89 = value_88
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_65, value_67, value_69, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = value_91
                    except (_Return, _Thrown) as _stmt_error:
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
                value_93 = local_t2p_l2851_bdb525e834_11
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                _stmt_stack[-1].append(value_95)
                value_96 = _Cell("newVar")
                _stmt_stack[-1].append(value_96)
                value_97 = _Cell(1.0)
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                _stmt_stack[-1].append(value_98)
                value_99 = _Cell(True)
                _stmt_stack[-1].append(value_99)
                value_100 = _Cell(True)
                _stmt_stack[-1].append(value_100)
                def value_101():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_101()
                    return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                value_102 = _roots.keep(value_101())
                value_103 = _Cell(value_102)
                _stmt_stack[-1].append(value_103)
                value_104 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_95, value_96, value_97, value_98, value_99, value_100, value_103)
                _stmt_stack[-1].append(value_104)
                value_105 = _Cell(value_104)
                _stmt_stack[-1].append(value_105)
                value_106 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_106)
                value_107 = _Cell(value_106)
                _stmt_stack[-1].append(value_107)
                with _roots.heap.scope_context:
                    try:
                        value_108 = local_t2p_l2843_3e13e3fdcc_0.get()
                        value_109 = _Cell(value_108)
                        value_110 = _Vector([value_109], 1)
                        local_t2p_l2860_cccc1bde53_110 = _roots.bind(_Cell(value_110))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_112 = _roots.keep(local_t2p_l2860_cccc1bde53_110)
                    value_113 = value_112
                value_114 = _Cell(value_113)
                _stmt_stack[-1].append(value_114)
                value_115 = _Cell("newVar")
                _stmt_stack[-1].append(value_115)
                value_116 = _Cell(True)
                _stmt_stack[-1].append(value_116)
                value_117 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_105, value_107, value_114, value_115, value_116)
                _stmt_stack[-1].append(value_117)
                value_118 = _Cell(value_117)
                _stmt_stack[-1].append(value_118)
                value_119 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_94, value_118)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_120 = local_t2p_l2850_d0c9530586_7.get()
                        local_t2p_l2861_b70f6fbd49_120 = value_120
                        _roots.scopes[-1].append(local_t2p_l2861_b70f6fbd49_120)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_122 = local_t2p_l2861_b70f6fbd49_120
                        value_123 = _Cell(value_122)
                        _stmt_stack[-1].append(value_123)
                        value_124 = "write"
                        value_125 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_124,))
                        _stmt_stack[-1].append(value_125)
                        value_126 = _Cell(value_125)
                        _stmt_stack[-1].append(value_126)
                        value_127 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_123, value_126)
                        _stmt_stack[-1].append(value_127)
                        local_t2p_l2862_12b3516db0_127 = value_127
                        _roots.scopes[-1].append(local_t2p_l2862_12b3516db0_127)
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_129 = local_t2p_l2861_b70f6fbd49_120
                        value_130 = _Cell(value_129)
                        _stmt_stack[-1].append(value_130)
                        value_131 = local_t2p_l2862_12b3516db0_127
                        value_132 = _Cell(value_131)
                        _stmt_stack[-1].append(value_132)
                        value_133 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_130, value_132)
                        _stmt_stack[-1].append(value_133)
                        local_t2p_l2863_f6417a77c1_133 = value_133
                        _roots.scopes[-1].append(local_t2p_l2863_f6417a77c1_133)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_135 = local_t2p_l2863_f6417a77c1_133
                    value_136 = _Cell(value_135)
                    _stmt_stack[-1].append(value_136)
                    value_137 = local_t2p_l2861_b70f6fbd49_120
                    value_138 = _Cell(value_137)
                    _stmt_stack[-1].append(value_138)
                    value_139 = local_t2p_l2862_12b3516db0_127
                    value_140 = _Cell(value_139)
                    _stmt_stack[-1].append(value_140)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_141 = "const "
                            value_142 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_141,))
                            _stmt_stack[-1].append(value_142)
                            value_143 = _Cell(value_142)
                            _stmt_stack[-1].append(value_143)
                            value_144 = local_t2p_l2851_bdb525e834_11
                            value_145 = _Cell(value_144)
                            _stmt_stack[-1].append(value_145)
                            value_146 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_145)
                            _stmt_stack[-1].append(value_146)
                            value_147 = _Cell(value_146)
                            _stmt_stack[-1].append(value_147)
                            value_148 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_147)
                            _stmt_stack[-1].append(value_148)
                            value_149 = _Cell(value_148)
                            _stmt_stack[-1].append(value_149)
                            value_150 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_143, value_149)
                            _stmt_stack[-1].append(value_150)
                            value_151 = _Cell(value_150)
                            _stmt_stack[-1].append(value_151)
                            value_152 = " = "
                            value_153 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_152,))
                            _stmt_stack[-1].append(value_153)
                            value_154 = _Cell(value_153)
                            _stmt_stack[-1].append(value_154)
                            value_155 = local_t2p_l2844_52f5119ac8_1.get()
                            _stmt_stack[-1].append(value_155)
                            value_156 = _Cell(value_155)
                            _stmt_stack[-1].append(value_156)
                            value_157 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_156)
                            _stmt_stack[-1].append(value_157)
                            value_158 = _Cell(value_157)
                            _stmt_stack[-1].append(value_158)
                            value_159 = "[k];"
                            value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                            _stmt_stack[-1].append(value_160)
                            value_161 = _Cell(value_160)
                            _stmt_stack[-1].append(value_161)
                            value_162 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_158, value_161)
                            _stmt_stack[-1].append(value_162)
                            value_163 = _Cell(value_162)
                            _stmt_stack[-1].append(value_163)
                            value_164 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_154, value_163)
                            _stmt_stack[-1].append(value_164)
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_151, value_165)
                            _stmt_stack[-1].append(value_166)
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = _roots.keep(_Vector([value_167], 1))
                            local_t2p_l2864_eb82e885b4_168 = _roots.bind(_Cell(value_168))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_170 = _roots.keep(local_t2p_l2864_eb82e885b4_168)
                        value_171 = value_170
                    value_172 = _Cell(value_171)
                    _stmt_stack[-1].append(value_172)
                    value_173 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_136, value_138, value_140, value_172)
                    _stmt_stack[-1].append(value_173)
                    value_174 = value_173
            except (_Return, _Thrown) as _stmt_error:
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
                value_175 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:11456")
                _stmt_stack[-1].append(value_175)
                value_176 = _Cell("compileChild")
                _stmt_stack[-1].append(value_176)
                value_177 = _Cell(4.0)
                _stmt_stack[-1].append(value_177)
                value_178 = _Cell("function compileChild(doc, ctx, schema, accessor, needsValue = true) {\n    const contentLen = doc.content.length;\n    const constantCount = ctx.constants.size;\n    const constantCounter = ctx.constantCounter;\n    const varCounter = ctx.varCounter;\n    try {\n        return generateCheck(doc, ctx, schema, accessor, needsValue);\n    }\n    catch (err) {\n        if (!(err instanceof ZodCompileUnsupportedError) || !err.islandable)\n            throw err;\n        doc.content.length = contentLen;\n        if (ctx.constants.size > constantCount) {\n            const trailing = Array.from(ctx.constants.keys()).slice(constantCount);\n            for (const k of trailing)\n                ctx.constants.delete(k);\n        }\n        ctx.constantCounter = constantCounter;\n        ctx.varCounter = varCounter;\n        return emitRuntimeIsland(doc, ctx, schema, accessor);\n    }\n}")
                _stmt_stack[-1].append(value_178)
                value_179 = _Cell(True)
                _stmt_stack[-1].append(value_179)
                value_180 = _Cell(True)
                _stmt_stack[-1].append(value_180)
                def value_181():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_181()
                    return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_0bcf042396), (state, ))
                value_182 = _roots.keep(value_181())
                value_183 = _Cell(value_182)
                _stmt_stack[-1].append(value_183)
                value_184 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_175, value_176, value_177, value_178, value_179, value_180, value_183)
                _stmt_stack[-1].append(value_184)
                value_185 = _Cell(value_184)
                _stmt_stack[-1].append(value_185)
                value_186 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_186)
                value_187 = _Cell(value_186)
                _stmt_stack[-1].append(value_187)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_188 = local_t2p_l2850_d0c9530586_7.get()
                        _stmt_stack[-1].append(value_188)
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = local_t2p_l2843_3e13e3fdcc_0.get()
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(value_190)
                        _stmt_stack[-1].append(value_191)
                        value_192 = local_t2p_l2845_44f7e27253_2.get()
                        _stmt_stack[-1].append(value_192)
                        value_193 = _Cell(value_192)
                        _stmt_stack[-1].append(value_193)
                        value_194 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_193)
                        _stmt_stack[-1].append(value_194)
                        value_195 = _Cell(value_194)
                        _stmt_stack[-1].append(value_195)
                        value_196 = local_t2p_l2851_bdb525e834_11
                        value_197 = _Cell(value_196)
                        _stmt_stack[-1].append(value_197)
                        value_198 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_197)
                        _stmt_stack[-1].append(value_198)
                        value_199 = _Cell(value_198)
                        _stmt_stack[-1].append(value_199)
                        value_200 = False
                        value_201 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_200,))
                        _stmt_stack[-1].append(value_201)
                        value_202 = _Cell(value_201)
                        _stmt_stack[-1].append(value_202)
                        value_203 = _roots.keep(_Vector([value_189, value_191, value_195, value_199, value_202], 5))
                        local_t2p_l2865_2f44a2d4a9_203 = _roots.bind(_Cell(value_203))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_205 = _roots.keep(local_t2p_l2865_2f44a2d4a9_203)
                    value_206 = value_205
                value_207 = _Cell(value_206)
                _stmt_stack[-1].append(value_207)
                value_208 = _Cell("compileChild")
                _stmt_stack[-1].append(value_208)
                value_209 = _Cell(True)
                _stmt_stack[-1].append(value_209)
                value_210 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_185, value_187, value_207, value_208, value_209)
                _stmt_stack[-1].append(value_210)
            except (_Return, _Thrown) as _stmt_error:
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
                value_211 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_211)
                return value_211
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3 = False
def fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3(state, local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9341c4f3c3 = True
    with state._heap.frame(state, (local_t2p_l2885_8148a133b5_0, local_t2p_l2886_4d7394d300_1, local_t2p_l2887_2942209dab_2, local_t2p_l2888_dbea72fed7_3, local_t2p_l2889_9fbe72d862_4, local_t2p_l2890_a92042bd63_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2885_8148a133b5_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2886_4d7394d300_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2890_a92042bd63_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2887_2942209dab_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2888_dbea72fed7_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2890_a92042bd63_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_4c1ee0d5a3(state, value_8, value_10, value_12, value_14, value_16, value_21)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0 = False
def fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0(state, local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0, unit_c5fed1039dd5, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_d2b2c50fd0 = True
    with state._heap.frame(state, (local_t2p_l3040_8d4f556b85_0, local_t2p_l3041_22d1556d89_1, local_t2p_l3042_efd38612e3_2, local_t2p_l3043_9c24a53cc0_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3041_22d1556d89_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3043_9c24a53cc0_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3040_8d4f556b85_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3043_9c24a53cc0_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_2a94e47f3a(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7(state, local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2, local_t2p_l3213_eb12f73439_3, local_t2p_l3214_48984233a4_4, local_t2p_l3215_10d0d0a9c3_5, local_t2p_l3216_bc47124302_6, local_t2p_l3217_77cf40e605_7, local_t2p_l3218_b80922c4e0_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7, unit_c5fed1039dd5, unit_d68edc6a040f
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_c as unit_d68edc6a040f
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1a3b75edf7 = True
    with state._heap.frame(state, (local_t2p_l3210_afda40da82_0, local_t2p_l3211_90eb69b7e1_1, local_t2p_l3212_dd6f0d125a_2, local_t2p_l3213_eb12f73439_3, local_t2p_l3214_48984233a4_4, local_t2p_l3215_10d0d0a9c3_5, local_t2p_l3216_bc47124302_6, local_t2p_l3217_77cf40e605_7, local_t2p_l3218_b80922c4e0_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3210_afda40da82_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3211_90eb69b7e1_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3212_dd6f0d125a_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3213_eb12f73439_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3214_48984233a4_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3218_b80922c4e0_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3215_10d0d0a9c3_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3216_bc47124302_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3218_b80922c4e0_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_d68edc6a040f.fn____npm_cache_packages_e149b34141797f1bdf_c44d7fe7a9(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df = False
def fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df(state, local_t2p_l3317_e2ce9b9b63_0, local_t2p_l3318_b6e4c7e105_1, local_t2p_l3319_f8c299f28e_2, local_t2p_l3320_0f29162ea1_3, local_t2p_l3321_1313c503ec_4, local_t2p_l3322_67e6dba040_5, local_t2p_l3323_94f13788cc_6, local_t2p_l3324_37eb72f12d_7, local_t2p_l3325_9e6930b6bb_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df, unit_b0a1f694f5e0, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_af8060f1df = True
    with state._heap.frame(state, (local_t2p_l3317_e2ce9b9b63_0, local_t2p_l3318_b6e4c7e105_1, local_t2p_l3319_f8c299f28e_2, local_t2p_l3320_0f29162ea1_3, local_t2p_l3321_1313c503ec_4, local_t2p_l3322_67e6dba040_5, local_t2p_l3323_94f13788cc_6, local_t2p_l3324_37eb72f12d_7, local_t2p_l3325_9e6930b6bb_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_10 = local_t2p_l3317_e2ce9b9b63_0.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3318_b6e4c7e105_1.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3319_f8c299f28e_2.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3320_0f29162ea1_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = local_t2p_l3321_1313c503ec_4.get()
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = local_t2p_l3325_9e6930b6bb_8.get()
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l3322_67e6dba040_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l3323_94f13788cc_6.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l3325_9e6930b6bb_8.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(0.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8749d10d92(state, value_11, value_13, value_15, value_17, value_19, value_21, value_23, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb = False
def fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb(state, local_t2p_l3374_81d8bdd079_0, local_t2p_l3375_6890180c13_1, local_t2p_l3376_4739abbcce_2, local_t2p_l3377_341d354dee_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb, unit_8fa2f7a08b7e, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_9 as unit_8fa2f7a08b7e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_2248127ecb = True
    with state._heap.frame(state, (local_t2p_l3374_81d8bdd079_0, local_t2p_l3375_6890180c13_1, local_t2p_l3376_4739abbcce_2, local_t2p_l3377_341d354dee_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3377_341d354dee_3.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3374_81d8bdd079_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3375_6890180c13_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3377_341d354dee_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = unit_8fa2f7a08b7e.fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d(state, value_6, value_8, value_10, value_15)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008 = False
def fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008(state, local_t2p_l3729_b204ce5382_0, local_t2p_l3730_b871854fc9_1, local_t2p_l3731_011b67aad9_2, local_t2p_l3732_29d3ada82f_3, local_t2p_l3733_df4760552a_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008, unit_c5fed1039dd5, unit_f8e191a28db2
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_c4d3577008 = True
    with state._heap.frame(state, (local_t2p_l3729_b204ce5382_0, local_t2p_l3730_b871854fc9_1, local_t2p_l3731_011b67aad9_2, local_t2p_l3732_29d3ada82f_3, local_t2p_l3733_df4760552a_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l3729_b204ce5382_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l3733_df4760552a_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l3730_b871854fc9_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l3731_011b67aad9_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l3733_df4760552a_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_fd2f9a1e64(state, value_7, value_9, value_11, value_13, value_18)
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
