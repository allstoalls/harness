# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from pcc_npm_zod._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from pcc_npm_zod import _values as _storage
_linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc = False
def fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc(state, local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, local_t2p_l441_8510a59661_2, local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc, unit_2fd2b32da27f, unit_31073c9e2e5f, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc:
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_9436d5aadc = True
    with state._heap.frame(state, (local_t2p_l439_3c123da189_0, local_t2p_l440_8d797c0d3a_1, local_t2p_l441_8510a59661_2, local_t2p_l442_981916214f_3, local_t2p_l443_7cdff1acde_4, local_t2p_l444_0c7325cf67_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("format")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l445_8af2c7bced_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = local_t2p_l445_8af2c7bced_9.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l443_7cdff1acde_4.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell("format")
                _stmt_stack[-1].append(value_15)
                value_16 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_14, value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_12, value_17)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_19 = local_t2p_l445_8af2c7bced_9.get()
                        _stmt_stack[-1].append(value_19)
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_20)
                        _stmt_stack[-1].append(value_21)
                        local_t2p_l446_a340583acc_21 = value_21
                        _roots.scopes[-1].append(local_t2p_l446_a340583acc_21)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l447_55e12650b7_22 = 6
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_24 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_26 = local_t2p_l447_55e12650b7_22
                                    value_27 = value_26 == 6
                                    value_28 = value_27
                                    if value_27:
                                        value_29 = local_t2p_l446_a340583acc_21
                                        value_30 = "safeint"
                                        value_31 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_30,))
                                        _stmt_stack[-1].append(value_31)
                                        value_32 = _storage._equal_e18b50ad06c684(value_29, value_31)
                                        value_28 = value_32
                                    if value_28:
                                        def value_33():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_33()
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
                                    value_34 = local_t2p_l447_55e12650b7_22
                                    value_35 = value_34 == 6
                                    value_36 = value_35
                                    if value_35:
                                        value_37 = local_t2p_l446_a340583acc_21
                                        value_38 = "int32"
                                        value_39 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_38,))
                                        _stmt_stack[-1].append(value_39)
                                        value_40 = _storage._equal_e18b50ad06c684(value_37, value_39)
                                        value_36 = value_40
                                    if value_36:
                                        def value_41():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_41()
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
                                    value_42 = local_t2p_l447_55e12650b7_22
                                    value_43 = value_42 == 6
                                    value_44 = value_43
                                    if value_43:
                                        value_45 = local_t2p_l446_a340583acc_21
                                        value_46 = "uint32"
                                        value_47 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_46,))
                                        _stmt_stack[-1].append(value_47)
                                        value_48 = _storage._equal_e18b50ad06c684(value_45, value_47)
                                        value_44 = value_48
                                    if value_44:
                                        def value_49():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_49()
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
                                    value_50 = local_t2p_l447_55e12650b7_22
                                    value_51 = value_50 == 6
                                    value_52 = value_51
                                    if value_51:
                                        value_53 = local_t2p_l446_a340583acc_21
                                        value_54 = "float32"
                                        value_55 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_54,))
                                        _stmt_stack[-1].append(value_55)
                                        value_56 = _storage._equal_e18b50ad06c684(value_53, value_55)
                                        value_52 = value_56
                                    if value_52:
                                        def value_57():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_57()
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
                                    value_58 = local_t2p_l447_55e12650b7_22
                                    value_59 = value_58 == 6
                                    value_60 = value_59
                                    if value_59:
                                        value_61 = local_t2p_l446_a340583acc_21
                                        value_62 = "float64"
                                        value_63 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_62,))
                                        _stmt_stack[-1].append(value_63)
                                        value_64 = _storage._equal_e18b50ad06c684(value_61, value_63)
                                        value_60 = value_64
                                    if value_60:
                                        def value_65():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_65()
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
                                    value_66 = local_t2p_l447_55e12650b7_22
                                    value_67 = value_66 == 6
                                    if value_67:
                                        def value_68():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            try:
                                                local_t2p_l447_55e12650b7_22 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_68()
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
                                    value_69 = local_t2p_l447_55e12650b7_22
                                    value_70 = value_69 <= 0
                                    if value_70:
                                        def value_71():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_72 = local_t2p_l442_981916214f_3.get()
                                                        local_t2p_l448_5962b1b3fa_72 = value_72
                                                        _roots.scopes[-1].append(local_t2p_l448_5962b1b3fa_72)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_74 = local_t2p_l448_5962b1b3fa_72
                                                        value_75 = _Cell(value_74)
                                                        _stmt_stack[-1].append(value_75)
                                                        value_76 = "write"
                                                        value_77 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_76,))
                                                        _stmt_stack[-1].append(value_77)
                                                        value_78 = _Cell(value_77)
                                                        _stmt_stack[-1].append(value_78)
                                                        value_79 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_75, value_78)
                                                        _stmt_stack[-1].append(value_79)
                                                        local_t2p_l449_a4336b834a_79 = value_79
                                                        _roots.scopes[-1].append(local_t2p_l449_a4336b834a_79)
                                                    with _roots.heap.statement_context:
                                                        value_81 = local_t2p_l448_5962b1b3fa_72
                                                        value_82 = _Cell(value_81)
                                                        _stmt_stack[-1].append(value_82)
                                                        value_83 = local_t2p_l449_a4336b834a_79
                                                        value_84 = _Cell(value_83)
                                                        _stmt_stack[-1].append(value_84)
                                                        value_85 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_82, value_84)
                                                        _stmt_stack[-1].append(value_85)
                                                        local_t2p_l450_ac16e4845a_85 = value_85
                                                        _roots.scopes[-1].append(local_t2p_l450_ac16e4845a_85)
                                                    value_87 = local_t2p_l450_ac16e4845a_85
                                                    value_88 = _Cell(value_87)
                                                    _stmt_stack[-1].append(value_88)
                                                    value_89 = local_t2p_l448_5962b1b3fa_72
                                                    value_90 = _Cell(value_89)
                                                    _stmt_stack[-1].append(value_90)
                                                    value_91 = local_t2p_l449_a4336b834a_79
                                                    value_92 = _Cell(value_91)
                                                    _stmt_stack[-1].append(value_92)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_93 = "if (!Number.isSafeInteger("
                                                            value_94 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_93,))
                                                            _stmt_stack[-1].append(value_94)
                                                            value_95 = _Cell(value_94)
                                                            _stmt_stack[-1].append(value_95)
                                                            value_96 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_96)
                                                            value_97 = _Cell(value_96)
                                                            _stmt_stack[-1].append(value_97)
                                                            value_98 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_97)
                                                            _stmt_stack[-1].append(value_98)
                                                            value_99 = _Cell(value_98)
                                                            _stmt_stack[-1].append(value_99)
                                                            value_100 = ")) return INVALID;"
                                                            value_101 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_100,))
                                                            _stmt_stack[-1].append(value_101)
                                                            value_102 = _Cell(value_101)
                                                            _stmt_stack[-1].append(value_102)
                                                            value_103 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_99, value_102)
                                                            _stmt_stack[-1].append(value_103)
                                                            value_104 = _Cell(value_103)
                                                            _stmt_stack[-1].append(value_104)
                                                            value_105 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_95, value_104)
                                                            _stmt_stack[-1].append(value_105)
                                                            value_106 = _Cell(value_105)
                                                            _stmt_stack[-1].append(value_106)
                                                            value_107 = _roots.keep(_Vector([value_106], 1))
                                                            local_t2p_l451_be64301109_107 = _roots.bind(_Cell(value_107))
                                                        value_109 = _roots.keep(local_t2p_l451_be64301109_107)
                                                        value_110 = value_109
                                                    value_111 = _Cell(value_110)
                                                    _stmt_stack[-1].append(value_111)
                                                    value_112 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_88, value_90, value_92, value_111)
                                                    _stmt_stack[-1].append(value_112)
                                                    value_113 = value_112
                                            _stmt_stack.append([])
                                            try:
                                                value_114 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                                                _stmt_stack[-1].append(value_114)
                                                raise _Thrown("_exception_1b50926a288f18", value_114, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_71()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_115 = local_t2p_l447_55e12650b7_22
                                    value_116 = value_115 <= 1
                                    if value_116:
                                        def value_117():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_118 = local_t2p_l442_981916214f_3.get()
                                                        local_t2p_l452_bb5b1c697e_118 = value_118
                                                        _roots.scopes[-1].append(local_t2p_l452_bb5b1c697e_118)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_120 = local_t2p_l452_bb5b1c697e_118
                                                        value_121 = _Cell(value_120)
                                                        _stmt_stack[-1].append(value_121)
                                                        value_122 = "write"
                                                        value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                                                        _stmt_stack[-1].append(value_123)
                                                        value_124 = _Cell(value_123)
                                                        _stmt_stack[-1].append(value_124)
                                                        value_125 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_121, value_124)
                                                        _stmt_stack[-1].append(value_125)
                                                        local_t2p_l453_89415d9cf4_125 = value_125
                                                        _roots.scopes[-1].append(local_t2p_l453_89415d9cf4_125)
                                                    with _roots.heap.statement_context:
                                                        value_127 = local_t2p_l452_bb5b1c697e_118
                                                        value_128 = _Cell(value_127)
                                                        _stmt_stack[-1].append(value_128)
                                                        value_129 = local_t2p_l453_89415d9cf4_125
                                                        value_130 = _Cell(value_129)
                                                        _stmt_stack[-1].append(value_130)
                                                        value_131 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_128, value_130)
                                                        _stmt_stack[-1].append(value_131)
                                                        local_t2p_l454_5c168e2a85_131 = value_131
                                                        _roots.scopes[-1].append(local_t2p_l454_5c168e2a85_131)
                                                    value_133 = local_t2p_l454_5c168e2a85_131
                                                    value_134 = _Cell(value_133)
                                                    _stmt_stack[-1].append(value_134)
                                                    value_135 = local_t2p_l452_bb5b1c697e_118
                                                    value_136 = _Cell(value_135)
                                                    _stmt_stack[-1].append(value_136)
                                                    value_137 = local_t2p_l453_89415d9cf4_125
                                                    value_138 = _Cell(value_137)
                                                    _stmt_stack[-1].append(value_138)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_139 = "if (!Number.isInteger("
                                                            value_140 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_139,))
                                                            _stmt_stack[-1].append(value_140)
                                                            value_141 = _Cell(value_140)
                                                            _stmt_stack[-1].append(value_141)
                                                            value_142 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_142)
                                                            value_143 = _Cell(value_142)
                                                            _stmt_stack[-1].append(value_143)
                                                            value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_143)
                                                            _stmt_stack[-1].append(value_144)
                                                            value_145 = _Cell(value_144)
                                                            _stmt_stack[-1].append(value_145)
                                                            value_146 = ") || "
                                                            value_147 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_146,))
                                                            _stmt_stack[-1].append(value_147)
                                                            value_148 = _Cell(value_147)
                                                            _stmt_stack[-1].append(value_148)
                                                            value_149 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_145, value_148)
                                                            _stmt_stack[-1].append(value_149)
                                                            value_150 = _Cell(value_149)
                                                            _stmt_stack[-1].append(value_150)
                                                            value_151 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_141, value_150)
                                                            _stmt_stack[-1].append(value_151)
                                                            value_152 = _Cell(value_151)
                                                            _stmt_stack[-1].append(value_152)
                                                            value_153 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_153)
                                                            value_154 = _Cell(value_153)
                                                            _stmt_stack[-1].append(value_154)
                                                            value_155 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_154)
                                                            _stmt_stack[-1].append(value_155)
                                                            value_156 = _Cell(value_155)
                                                            _stmt_stack[-1].append(value_156)
                                                            value_157 = " < -2147483648 || "
                                                            value_158 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_157,))
                                                            _stmt_stack[-1].append(value_158)
                                                            value_159 = _Cell(value_158)
                                                            _stmt_stack[-1].append(value_159)
                                                            value_160 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_156, value_159)
                                                            _stmt_stack[-1].append(value_160)
                                                            value_161 = _Cell(value_160)
                                                            _stmt_stack[-1].append(value_161)
                                                            value_162 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_162)
                                                            value_163 = _Cell(value_162)
                                                            _stmt_stack[-1].append(value_163)
                                                            value_164 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_163)
                                                            _stmt_stack[-1].append(value_164)
                                                            value_165 = _Cell(value_164)
                                                            _stmt_stack[-1].append(value_165)
                                                            value_166 = " > 2147483647) return INVALID;"
                                                            value_167 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_166,))
                                                            _stmt_stack[-1].append(value_167)
                                                            value_168 = _Cell(value_167)
                                                            _stmt_stack[-1].append(value_168)
                                                            value_169 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_165, value_168)
                                                            _stmt_stack[-1].append(value_169)
                                                            value_170 = _Cell(value_169)
                                                            _stmt_stack[-1].append(value_170)
                                                            value_171 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_161, value_170)
                                                            _stmt_stack[-1].append(value_171)
                                                            value_172 = _Cell(value_171)
                                                            _stmt_stack[-1].append(value_172)
                                                            value_173 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_152, value_172)
                                                            _stmt_stack[-1].append(value_173)
                                                            value_174 = _Cell(value_173)
                                                            _stmt_stack[-1].append(value_174)
                                                            value_175 = _roots.keep(_Vector([value_174], 1))
                                                            local_t2p_l455_0676711305_175 = _roots.bind(_Cell(value_175))
                                                        value_177 = _roots.keep(local_t2p_l455_0676711305_175)
                                                        value_178 = value_177
                                                    value_179 = _Cell(value_178)
                                                    _stmt_stack[-1].append(value_179)
                                                    value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_134, value_136, value_138, value_179)
                                                    _stmt_stack[-1].append(value_180)
                                                    value_181 = value_180
                                            _stmt_stack.append([])
                                            try:
                                                value_182 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                                                _stmt_stack[-1].append(value_182)
                                                raise _Thrown("_exception_1b50926a288f18", value_182, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_117()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_183 = local_t2p_l447_55e12650b7_22
                                    value_184 = value_183 <= 2
                                    if value_184:
                                        def value_185():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_186 = local_t2p_l442_981916214f_3.get()
                                                        local_t2p_l456_b9221b7e47_186 = value_186
                                                        _roots.scopes[-1].append(local_t2p_l456_b9221b7e47_186)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_188 = local_t2p_l456_b9221b7e47_186
                                                        value_189 = _Cell(value_188)
                                                        _stmt_stack[-1].append(value_189)
                                                        value_190 = "write"
                                                        value_191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_190,))
                                                        _stmt_stack[-1].append(value_191)
                                                        value_192 = _Cell(value_191)
                                                        _stmt_stack[-1].append(value_192)
                                                        value_193 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_189, value_192)
                                                        _stmt_stack[-1].append(value_193)
                                                        local_t2p_l457_5c93c63624_193 = value_193
                                                        _roots.scopes[-1].append(local_t2p_l457_5c93c63624_193)
                                                    with _roots.heap.statement_context:
                                                        value_195 = local_t2p_l456_b9221b7e47_186
                                                        value_196 = _Cell(value_195)
                                                        _stmt_stack[-1].append(value_196)
                                                        value_197 = local_t2p_l457_5c93c63624_193
                                                        value_198 = _Cell(value_197)
                                                        _stmt_stack[-1].append(value_198)
                                                        value_199 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_196, value_198)
                                                        _stmt_stack[-1].append(value_199)
                                                        local_t2p_l458_738c2d6f83_199 = value_199
                                                        _roots.scopes[-1].append(local_t2p_l458_738c2d6f83_199)
                                                    value_201 = local_t2p_l458_738c2d6f83_199
                                                    value_202 = _Cell(value_201)
                                                    _stmt_stack[-1].append(value_202)
                                                    value_203 = local_t2p_l456_b9221b7e47_186
                                                    value_204 = _Cell(value_203)
                                                    _stmt_stack[-1].append(value_204)
                                                    value_205 = local_t2p_l457_5c93c63624_193
                                                    value_206 = _Cell(value_205)
                                                    _stmt_stack[-1].append(value_206)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_207 = "if (!Number.isInteger("
                                                            value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                                            _stmt_stack[-1].append(value_208)
                                                            value_209 = _Cell(value_208)
                                                            _stmt_stack[-1].append(value_209)
                                                            value_210 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_210)
                                                            value_211 = _Cell(value_210)
                                                            _stmt_stack[-1].append(value_211)
                                                            value_212 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_211)
                                                            _stmt_stack[-1].append(value_212)
                                                            value_213 = _Cell(value_212)
                                                            _stmt_stack[-1].append(value_213)
                                                            value_214 = ") || "
                                                            value_215 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_214,))
                                                            _stmt_stack[-1].append(value_215)
                                                            value_216 = _Cell(value_215)
                                                            _stmt_stack[-1].append(value_216)
                                                            value_217 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_213, value_216)
                                                            _stmt_stack[-1].append(value_217)
                                                            value_218 = _Cell(value_217)
                                                            _stmt_stack[-1].append(value_218)
                                                            value_219 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_209, value_218)
                                                            _stmt_stack[-1].append(value_219)
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = _Cell(value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_222)
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = _Cell(value_223)
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = " < 0 || "
                                                            value_226 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_225,))
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = _Cell(value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_224, value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = _Cell(value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = _Cell(value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = _Cell(value_232)
                                                            _stmt_stack[-1].append(value_233)
                                                            value_234 = " > 4294967295) return INVALID;"
                                                            value_235 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_234,))
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = _Cell(value_235)
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_233, value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = _Cell(value_237)
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_229, value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = _Cell(value_239)
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_220, value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = _Cell(value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = _roots.keep(_Vector([value_242], 1))
                                                            local_t2p_l459_f025a8fe43_243 = _roots.bind(_Cell(value_243))
                                                        value_245 = _roots.keep(local_t2p_l459_f025a8fe43_243)
                                                        value_246 = value_245
                                                    value_247 = _Cell(value_246)
                                                    _stmt_stack[-1].append(value_247)
                                                    value_248 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_202, value_204, value_206, value_247)
                                                    _stmt_stack[-1].append(value_248)
                                                    value_249 = value_248
                                            _stmt_stack.append([])
                                            try:
                                                value_250 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                                                _stmt_stack[-1].append(value_250)
                                                raise _Thrown("_exception_1b50926a288f18", value_250, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_185()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_251 = local_t2p_l447_55e12650b7_22
                                    value_252 = value_251 <= 3
                                    if value_252:
                                        def value_253():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_254 = local_t2p_l442_981916214f_3.get()
                                                        local_t2p_l460_9b507ad7c4_254 = value_254
                                                        _roots.scopes[-1].append(local_t2p_l460_9b507ad7c4_254)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_256 = local_t2p_l460_9b507ad7c4_254
                                                        value_257 = _Cell(value_256)
                                                        _stmt_stack[-1].append(value_257)
                                                        value_258 = "write"
                                                        value_259 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_258,))
                                                        _stmt_stack[-1].append(value_259)
                                                        value_260 = _Cell(value_259)
                                                        _stmt_stack[-1].append(value_260)
                                                        value_261 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_257, value_260)
                                                        _stmt_stack[-1].append(value_261)
                                                        local_t2p_l461_2459c399db_261 = value_261
                                                        _roots.scopes[-1].append(local_t2p_l461_2459c399db_261)
                                                    with _roots.heap.statement_context:
                                                        value_263 = local_t2p_l460_9b507ad7c4_254
                                                        value_264 = _Cell(value_263)
                                                        _stmt_stack[-1].append(value_264)
                                                        value_265 = local_t2p_l461_2459c399db_261
                                                        value_266 = _Cell(value_265)
                                                        _stmt_stack[-1].append(value_266)
                                                        value_267 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_264, value_266)
                                                        _stmt_stack[-1].append(value_267)
                                                        local_t2p_l462_8dbc4a143e_267 = value_267
                                                        _roots.scopes[-1].append(local_t2p_l462_8dbc4a143e_267)
                                                    value_269 = local_t2p_l462_8dbc4a143e_267
                                                    value_270 = _Cell(value_269)
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = local_t2p_l460_9b507ad7c4_254
                                                    value_272 = _Cell(value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = local_t2p_l461_2459c399db_261
                                                    value_274 = _Cell(value_273)
                                                    _stmt_stack[-1].append(value_274)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_275 = "if (!Number.isFinite("
                                                            value_276 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_275,))
                                                            _stmt_stack[-1].append(value_276)
                                                            value_277 = _Cell(value_276)
                                                            _stmt_stack[-1].append(value_277)
                                                            value_278 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_278)
                                                            value_279 = _Cell(value_278)
                                                            _stmt_stack[-1].append(value_279)
                                                            value_280 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_279)
                                                            _stmt_stack[-1].append(value_280)
                                                            value_281 = _Cell(value_280)
                                                            _stmt_stack[-1].append(value_281)
                                                            value_282 = ") || "
                                                            value_283 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_282,))
                                                            _stmt_stack[-1].append(value_283)
                                                            value_284 = _Cell(value_283)
                                                            _stmt_stack[-1].append(value_284)
                                                            value_285 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_281, value_284)
                                                            _stmt_stack[-1].append(value_285)
                                                            value_286 = _Cell(value_285)
                                                            _stmt_stack[-1].append(value_286)
                                                            value_287 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_277, value_286)
                                                            _stmt_stack[-1].append(value_287)
                                                            value_288 = _Cell(value_287)
                                                            _stmt_stack[-1].append(value_288)
                                                            value_289 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_289)
                                                            value_290 = _Cell(value_289)
                                                            _stmt_stack[-1].append(value_290)
                                                            value_291 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_290)
                                                            _stmt_stack[-1].append(value_291)
                                                            value_292 = _Cell(value_291)
                                                            _stmt_stack[-1].append(value_292)
                                                            value_293 = " < -3.4028234663852886e38 || "
                                                            value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_293,))
                                                            _stmt_stack[-1].append(value_294)
                                                            value_295 = _Cell(value_294)
                                                            _stmt_stack[-1].append(value_295)
                                                            value_296 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_292, value_295)
                                                            _stmt_stack[-1].append(value_296)
                                                            value_297 = _Cell(value_296)
                                                            _stmt_stack[-1].append(value_297)
                                                            value_298 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_298)
                                                            value_299 = _Cell(value_298)
                                                            _stmt_stack[-1].append(value_299)
                                                            value_300 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_299)
                                                            _stmt_stack[-1].append(value_300)
                                                            value_301 = _Cell(value_300)
                                                            _stmt_stack[-1].append(value_301)
                                                            value_302 = " > 3.4028234663852886e38) return INVALID;"
                                                            value_303 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_302,))
                                                            _stmt_stack[-1].append(value_303)
                                                            value_304 = _Cell(value_303)
                                                            _stmt_stack[-1].append(value_304)
                                                            value_305 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_301, value_304)
                                                            _stmt_stack[-1].append(value_305)
                                                            value_306 = _Cell(value_305)
                                                            _stmt_stack[-1].append(value_306)
                                                            value_307 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_297, value_306)
                                                            _stmt_stack[-1].append(value_307)
                                                            value_308 = _Cell(value_307)
                                                            _stmt_stack[-1].append(value_308)
                                                            value_309 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_288, value_308)
                                                            _stmt_stack[-1].append(value_309)
                                                            value_310 = _Cell(value_309)
                                                            _stmt_stack[-1].append(value_310)
                                                            value_311 = _roots.keep(_Vector([value_310], 1))
                                                            local_t2p_l463_04970c883d_311 = _roots.bind(_Cell(value_311))
                                                        value_313 = _roots.keep(local_t2p_l463_04970c883d_311)
                                                        value_314 = value_313
                                                    value_315 = _Cell(value_314)
                                                    _stmt_stack[-1].append(value_315)
                                                    value_316 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_270, value_272, value_274, value_315)
                                                    _stmt_stack[-1].append(value_316)
                                                    value_317 = value_316
                                            _stmt_stack.append([])
                                            try:
                                                value_318 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                                                _stmt_stack[-1].append(value_318)
                                                raise _Thrown("_exception_1b50926a288f18", value_318, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_253()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_319 = local_t2p_l447_55e12650b7_22
                                    value_320 = value_319 <= 4
                                    if value_320:
                                        def value_321():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_322 = local_t2p_l442_981916214f_3.get()
                                                        local_t2p_l464_06b95a23fa_322 = value_322
                                                        _roots.scopes[-1].append(local_t2p_l464_06b95a23fa_322)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_324 = local_t2p_l464_06b95a23fa_322
                                                        value_325 = _Cell(value_324)
                                                        _stmt_stack[-1].append(value_325)
                                                        value_326 = "write"
                                                        value_327 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_326,))
                                                        _stmt_stack[-1].append(value_327)
                                                        value_328 = _Cell(value_327)
                                                        _stmt_stack[-1].append(value_328)
                                                        value_329 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_325, value_328)
                                                        _stmt_stack[-1].append(value_329)
                                                        local_t2p_l465_674f3ec0aa_329 = value_329
                                                        _roots.scopes[-1].append(local_t2p_l465_674f3ec0aa_329)
                                                    with _roots.heap.statement_context:
                                                        value_331 = local_t2p_l464_06b95a23fa_322
                                                        value_332 = _Cell(value_331)
                                                        _stmt_stack[-1].append(value_332)
                                                        value_333 = local_t2p_l465_674f3ec0aa_329
                                                        value_334 = _Cell(value_333)
                                                        _stmt_stack[-1].append(value_334)
                                                        value_335 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_332, value_334)
                                                        _stmt_stack[-1].append(value_335)
                                                        local_t2p_l466_b2a921a891_335 = value_335
                                                        _roots.scopes[-1].append(local_t2p_l466_b2a921a891_335)
                                                    value_337 = local_t2p_l466_b2a921a891_335
                                                    value_338 = _Cell(value_337)
                                                    _stmt_stack[-1].append(value_338)
                                                    value_339 = local_t2p_l464_06b95a23fa_322
                                                    value_340 = _Cell(value_339)
                                                    _stmt_stack[-1].append(value_340)
                                                    value_341 = local_t2p_l465_674f3ec0aa_329
                                                    value_342 = _Cell(value_341)
                                                    _stmt_stack[-1].append(value_342)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_343 = "if (!Number.isFinite("
                                                            value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                                            _stmt_stack[-1].append(value_344)
                                                            value_345 = _Cell(value_344)
                                                            _stmt_stack[-1].append(value_345)
                                                            value_346 = local_t2p_l444_0c7325cf67_5.get()
                                                            _stmt_stack[-1].append(value_346)
                                                            value_347 = _Cell(value_346)
                                                            _stmt_stack[-1].append(value_347)
                                                            value_348 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_347)
                                                            _stmt_stack[-1].append(value_348)
                                                            value_349 = _Cell(value_348)
                                                            _stmt_stack[-1].append(value_349)
                                                            value_350 = ")) return INVALID;"
                                                            value_351 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_350,))
                                                            _stmt_stack[-1].append(value_351)
                                                            value_352 = _Cell(value_351)
                                                            _stmt_stack[-1].append(value_352)
                                                            value_353 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_349, value_352)
                                                            _stmt_stack[-1].append(value_353)
                                                            value_354 = _Cell(value_353)
                                                            _stmt_stack[-1].append(value_354)
                                                            value_355 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_345, value_354)
                                                            _stmt_stack[-1].append(value_355)
                                                            value_356 = _Cell(value_355)
                                                            _stmt_stack[-1].append(value_356)
                                                            value_357 = _roots.keep(_Vector([value_356], 1))
                                                            local_t2p_l467_77efe3b9a4_357 = _roots.bind(_Cell(value_357))
                                                        value_359 = _roots.keep(local_t2p_l467_77efe3b9a4_357)
                                                        value_360 = value_359
                                                    value_361 = _Cell(value_360)
                                                    _stmt_stack[-1].append(value_361)
                                                    value_362 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_338, value_340, value_342, value_361)
                                                    _stmt_stack[-1].append(value_362)
                                                    value_363 = value_362
                                            _stmt_stack.append([])
                                            try:
                                                value_364 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_e90de72bcb._empty_0
                                                _stmt_stack[-1].append(value_364)
                                                raise _Thrown("_exception_1b50926a288f18", value_364, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_321()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_365 = local_t2p_l447_55e12650b7_22
                                    value_366 = value_365 <= 5
                                    if value_366:
                                        def value_367():
                                            nonlocal local_t2p_l447_55e12650b7_22
                                            with _roots.heap.statement_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_368 = local_t2p_l445_8af2c7bced_9.get()
                                                            _stmt_stack[-1].append(value_368)
                                                            value_369 = _Cell(value_368)
                                                            _stmt_stack[-1].append(value_369)
                                                            value_370 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_369)
                                                            _stmt_stack[-1].append(value_370)
                                                        value_371 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_371)
                                                        value_372 = value_371
                                                with _roots.heap.statement_context:
                                                    value_373 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                    _stmt_stack[-1].append(value_373)
                                                    value_374 = _Cell(value_373)
                                                    _stmt_stack[-1].append(value_374)
                                                    value_375 = _Cell("ZodCompileUnsupportedError")
                                                    _stmt_stack[-1].append(value_375)
                                                    value_376 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_374, value_375)
                                                    _stmt_stack[-1].append(value_376)
                                                    value_377 = _Cell(value_376)
                                                    _stmt_stack[-1].append(value_377)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_378 = "number format "
                                                            value_379 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_378,))
                                                            _stmt_stack[-1].append(value_379)
                                                            value_380 = _Cell(value_379)
                                                            _stmt_stack[-1].append(value_380)
                                                            value_381 = local_t2p_l445_8af2c7bced_9.get()
                                                            _stmt_stack[-1].append(value_381)
                                                            value_382 = _Cell(value_381)
                                                            _stmt_stack[-1].append(value_382)
                                                            value_383 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_382)
                                                            _stmt_stack[-1].append(value_383)
                                                            value_384 = _Cell(value_383)
                                                            _stmt_stack[-1].append(value_384)
                                                            value_385 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_384)
                                                            _stmt_stack[-1].append(value_385)
                                                            value_386 = _Cell(value_385)
                                                            _stmt_stack[-1].append(value_386)
                                                            value_387 = ""
                                                            value_388 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_387,))
                                                            _stmt_stack[-1].append(value_388)
                                                            value_389 = _Cell(value_388)
                                                            _stmt_stack[-1].append(value_389)
                                                            value_390 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_386, value_389)
                                                            _stmt_stack[-1].append(value_390)
                                                            value_391 = _Cell(value_390)
                                                            _stmt_stack[-1].append(value_391)
                                                            value_392 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_380, value_391)
                                                            _stmt_stack[-1].append(value_392)
                                                            value_393 = _Cell(value_392)
                                                            _stmt_stack[-1].append(value_393)
                                                            value_394 = _roots.keep(_Vector([value_393], 1))
                                                            local_t2p_l468_2160f67ed6_394 = _roots.bind(_Cell(value_394))
                                                        value_396 = _roots.keep(local_t2p_l468_2160f67ed6_394)
                                                        value_397 = value_396
                                                    value_398 = _Cell(value_397)
                                                    _stmt_stack[-1].append(value_398)
                                                    value_399 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_377, value_398)
                                                    _stmt_stack[-1].append(value_399)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_399, True)
                                        value_367()
                                    else:
                                        pass
                            except _Thrown as value_25:
                                if value_25.type_key == "_exception_1b50926a288f18":
                                    with _roots.heap.scope_context:
                                        local_t2p_l469_aa49a37ac2_399 = _roots.bind(_Cell(value_25.value))
                                else:
                                    raise
                        except BaseException as value_25:
                            value_24 = value_25
                        if not isinstance(value_24, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_24):
                                    pass
                            except BaseException as value_25:
                                value_24 = value_25
                        if value_24 is not None:
                            raise value_24
            _stmt_stack.append([])
            try:
                value_401 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_401)
                raise _Return(value_401)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12 = False
def fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12(state, local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12, unit_00ad6fb9aff2, unit_116b1926e7a0, unit_20d5a04e0279, unit_232313f05355, unit_2fd2b32da27f, unit_3096248fcb8f, unit_31073c9e2e5f, unit_444b26dc5b65, unit_67ea2f6cc884, unit_71e806ae5b9b, unit_8bbb157562b1, unit_932fa0dc201b, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_b0a1f694f5e0, unit_b33c606c9e38, unit_d79bc5f7d0bd, unit_d8c8de904049, unit_e96060603661, unit_eb829ee37b31, unit_f3e69b8f1871, unit_f8e191a28db2, unit_fa6768f26563, unit_ffbe78d6f837
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_f as unit_00ad6fb9aff2
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_6 as unit_116b1926e7a0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_e as unit_20d5a04e0279
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import compile_d5b4072fe4 as unit_2fd2b32da27f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4 import types as unit_31073c9e2e5f
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_b as unit_444b26dc5b65
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_0 as unit_932fa0dc201b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_1 as unit_b0a1f694f5e0
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_d as unit_b33c606c9e38
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_7 as unit_d8c8de904049
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_3 as unit_f8e191a28db2
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_a as unit_ffbe78d6f837
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_0db58c3e12 = True
    with state._heap.frame(state, (local_t2p_l791_77a3dcc44d_0, local_t2p_l792_e80decd9ae_1, local_t2p_l793_344a959441_2, local_t2p_l794_27b0d47a26_3, local_t2p_l795_04ea3e215e_4, local_t2p_l796_5bc983b448_5, local_t2p_l797_4bfa0013d6_6, local_t2p_l798_4cfe301086_7,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_9 = local_t2p_l798_4cfe301086_7.get()
                        local_t2p_l799_63244c57b8_9 = value_9
                        _roots.scopes[-1].append(local_t2p_l799_63244c57b8_9)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_11 = local_t2p_l799_63244c57b8_9
                    value_12 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_12)
                    value_13 = _storage._equal_e18b50ad06c684(value_11, value_12)
                    if value_13:
                        value_15 = True
                        value_16 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_15,))
                        _stmt_stack[-1].append(value_16)
                        value_14 = value_16
                    else:
                        value_17 = local_t2p_l799_63244c57b8_9
                        value_14 = value_17
                    value_18 = _roots.keep(value_14)
                local_t2p_l800_01416cdfca_18 = value_18
                _roots.scopes[-1].append(local_t2p_l800_01416cdfca_18)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                local_t2p_l801_04995216b3_22 = value_22
                _roots.scopes[-1].append(local_t2p_l801_04995216b3_22)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_24 = _Cell("type")
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(False)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_24, value_25)
                _stmt_stack[-1].append(value_26)
                local_t2p_l802_ff0ab0d4d6_26 = _roots.bind(_Cell(value_26))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_28 = _Cell("buildsValue")
                _stmt_stack[-1].append(value_28)
                value_29 = _Cell(False)
                _stmt_stack[-1].append(value_29)
                value_30 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_28, value_29)
                _stmt_stack[-1].append(value_30)
                local_t2p_l803_d977491218_30 = _roots.bind(_Cell(value_30))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_32 = _Cell("typeAccessor")
                _stmt_stack[-1].append(value_32)
                value_33 = _Cell(True)
                _stmt_stack[-1].append(value_33)
                value_34 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_32, value_33)
                _stmt_stack[-1].append(value_34)
                local_t2p_l804_35ac0914a3_34 = _roots.bind(_Cell(value_34))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_36 = local_t2p_l801_04995216b3_22
                value_37 = _Cell(value_36)
                _stmt_stack[-1].append(value_37)
                value_38 = local_t2p_l796_5bc983b448_5.get()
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
                value_47 = local_t2p_l802_ff0ab0d4d6_26.get()
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell(value_47)
                _stmt_stack[-1].append(value_48)
                value_49 = local_t2p_l801_04995216b3_22
                value_50 = _Cell(value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = _Cell(value_51)
                _stmt_stack[-1].append(value_52)
                value_53 = _Cell("type")
                _stmt_stack[-1].append(value_53)
                value_54 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_52, value_53)
                _stmt_stack[-1].append(value_54)
                value_55 = _Cell(value_54)
                _stmt_stack[-1].append(value_55)
                value_56 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_48, value_55)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_57 = local_t2p_l801_04995216b3_22
                value_58 = _Cell(value_57)
                _stmt_stack[-1].append(value_58)
                value_59 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_58)
                _stmt_stack[-1].append(value_59)
                value_60 = _Cell(value_59)
                _stmt_stack[-1].append(value_60)
                value_61 = _Cell("coerce")
                _stmt_stack[-1].append(value_61)
                value_62 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_60, value_61)
                _stmt_stack[-1].append(value_62)
                value_63 = _Cell(value_62)
                _stmt_stack[-1].append(value_63)
                value_64 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_63)
                if value_64:
                    _stmt_stack.append([])
                    try:
                        value_65 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                        _stmt_stack[-1].append(value_65)
                        value_66 = _Cell(value_65)
                        _stmt_stack[-1].append(value_66)
                        value_67 = _Cell("ZodCompileUnsupportedError")
                        _stmt_stack[-1].append(value_67)
                        value_68 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_66, value_67)
                        _stmt_stack[-1].append(value_68)
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_70 = "coercion (z.coerce."
                                value_71 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_70,))
                                _stmt_stack[-1].append(value_71)
                                value_72 = _Cell(value_71)
                                _stmt_stack[-1].append(value_72)
                                value_73 = local_t2p_l802_ff0ab0d4d6_26.get()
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
                                value_79 = "())"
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
                                local_t2p_l805_7b21692dbc_86 = _roots.bind(_Cell(value_86))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_88 = _roots.keep(local_t2p_l805_7b21692dbc_86)
                            value_89 = value_88
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_69, value_90)
                        _stmt_stack[-1].append(value_91)
                        raise _Thrown("_exception_e18b50ad06c684", value_91, True)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_92 = local_t2p_l803_d977491218_30.get()
                _stmt_stack[-1].append(value_92)
                value_93 = _Cell(value_92)
                _stmt_stack[-1].append(value_93)
                with _roots.heap.scope_context:
                    try:
                        value_94 = local_t2p_l800_01416cdfca_18
                        local_t2p_l806_16615175a1_94 = value_94
                        _roots.scopes[-1].append(local_t2p_l806_16615175a1_94)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_96 = local_t2p_l806_16615175a1_94
                    value_97 = _Cell(value_96)
                    _stmt_stack[-1].append(value_97)
                    value_98 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_97)
                    if value_98:
                        value_100 = local_t2p_l806_16615175a1_94
                        value_99 = value_100
                    else:
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_101 = local_t2p_l801_04995216b3_22
                                value_102 = _Cell(value_101)
                                _stmt_stack[-1].append(value_102)
                                value_103 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_102)
                                _stmt_stack[-1].append(value_103)
                                value_104 = _Cell(value_103)
                                _stmt_stack[-1].append(value_104)
                                value_105 = _Cell("checks")
                                _stmt_stack[-1].append(value_105)
                                value_106 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_104, value_105)
                                _stmt_stack[-1].append(value_106)
                                local_t2p_l807_11a7516021_106 = value_106
                                _roots.scopes[-1].append(local_t2p_l807_11a7516021_106)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_108 = local_t2p_l807_11a7516021_106
                            value_109 = value_108.tag
                            value_110 = value_109 == 0
                            value_111 = value_110
                            if not value_110:
                                value_112 = local_t2p_l807_11a7516021_106
                                value_113 = value_112.tag
                                value_114 = value_113 == 1
                                value_111 = value_114
                            if value_111:
                                value_116 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                _stmt_stack[-1].append(value_116)
                                value_115 = value_116
                            else:
                                value_117 = local_t2p_l807_11a7516021_106
                                value_118 = _Cell(value_117)
                                _stmt_stack[-1].append(value_118)
                                value_119 = _Cell("length")
                                _stmt_stack[-1].append(value_119)
                                value_120 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_118, value_119)
                                _stmt_stack[-1].append(value_120)
                                value_115 = value_120
                            value_121 = _roots.keep(value_115)
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        value_123 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_122)
                        value_124 = not (value_123)
                        value_125 = value_124
                        value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_125,))
                        _stmt_stack[-1].append(value_126)
                        value_127 = _Cell(value_126)
                        _stmt_stack[-1].append(value_127)
                        value_128 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_127)
                        value_129 = not (value_128)
                        value_130 = value_129
                        value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_130,))
                        _stmt_stack[-1].append(value_131)
                        value_99 = value_131
                    value_132 = _roots.keep(value_99)
                value_133 = _Cell(value_132)
                _stmt_stack[-1].append(value_133)
                value_134 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_93, value_133)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_135 = local_t2p_l804_35ac0914a3_34.get()
                _stmt_stack[-1].append(value_135)
                value_136 = _Cell(value_135)
                _stmt_stack[-1].append(value_136)
                value_137 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_137)
                value_138 = _Cell(value_137)
                _stmt_stack[-1].append(value_138)
                value_139 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_136, value_138)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_140 = local_t2p_l802_ff0ab0d4d6_26.get()
                        _stmt_stack[-1].append(value_140)
                        value_141 = _Cell(value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_141)
                        _stmt_stack[-1].append(value_142)
                        local_t2p_l808_fcfd6368a8_142 = value_142
                        _roots.scopes[-1].append(local_t2p_l808_fcfd6368a8_142)
                    except (_Return, _Thrown) as _stmt_error:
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
                        local_t2p_l809_89e6ac0d34_143 = 38
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    with _roots.heap.statement_context:
                        value_145 = None
                        try:
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_147 = local_t2p_l809_89e6ac0d34_143
                                    value_148 = value_147 == 38
                                    value_149 = value_148
                                    if value_148:
                                        value_150 = local_t2p_l808_fcfd6368a8_142
                                        value_151 = "string"
                                        value_152 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_151,))
                                        _stmt_stack[-1].append(value_152)
                                        value_153 = _storage._equal_e18b50ad06c684(value_150, value_152)
                                        value_149 = value_153
                                    if value_149:
                                        def value_154():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 0
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_154()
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
                                    value_155 = local_t2p_l809_89e6ac0d34_143
                                    value_156 = value_155 == 38
                                    value_157 = value_156
                                    if value_156:
                                        value_158 = local_t2p_l808_fcfd6368a8_142
                                        value_159 = "number"
                                        value_160 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_159,))
                                        _stmt_stack[-1].append(value_160)
                                        value_161 = _storage._equal_e18b50ad06c684(value_158, value_160)
                                        value_157 = value_161
                                    if value_157:
                                        def value_162():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 1
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_162()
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
                                    value_163 = local_t2p_l809_89e6ac0d34_143
                                    value_164 = value_163 == 38
                                    value_165 = value_164
                                    if value_164:
                                        value_166 = local_t2p_l808_fcfd6368a8_142
                                        value_167 = "boolean"
                                        value_168 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_167,))
                                        _stmt_stack[-1].append(value_168)
                                        value_169 = _storage._equal_e18b50ad06c684(value_166, value_168)
                                        value_165 = value_169
                                    if value_165:
                                        def value_170():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 2
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_170()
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
                                    value_171 = local_t2p_l809_89e6ac0d34_143
                                    value_172 = value_171 == 38
                                    value_173 = value_172
                                    if value_172:
                                        value_174 = local_t2p_l808_fcfd6368a8_142
                                        value_175 = "bigint"
                                        value_176 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_175,))
                                        _stmt_stack[-1].append(value_176)
                                        value_177 = _storage._equal_e18b50ad06c684(value_174, value_176)
                                        value_173 = value_177
                                    if value_173:
                                        def value_178():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 3
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_178()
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
                                    value_179 = local_t2p_l809_89e6ac0d34_143
                                    value_180 = value_179 == 38
                                    value_181 = value_180
                                    if value_180:
                                        value_182 = local_t2p_l808_fcfd6368a8_142
                                        value_183 = "symbol"
                                        value_184 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_183,))
                                        _stmt_stack[-1].append(value_184)
                                        value_185 = _storage._equal_e18b50ad06c684(value_182, value_184)
                                        value_181 = value_185
                                    if value_181:
                                        def value_186():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 4
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_186()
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
                                    value_187 = local_t2p_l809_89e6ac0d34_143
                                    value_188 = value_187 == 38
                                    value_189 = value_188
                                    if value_188:
                                        value_190 = local_t2p_l808_fcfd6368a8_142
                                        value_191 = "undefined"
                                        value_192 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_191,))
                                        _stmt_stack[-1].append(value_192)
                                        value_193 = _storage._equal_e18b50ad06c684(value_190, value_192)
                                        value_189 = value_193
                                    if value_189:
                                        def value_194():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 5
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_194()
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
                                    value_195 = local_t2p_l809_89e6ac0d34_143
                                    value_196 = value_195 == 38
                                    value_197 = value_196
                                    if value_196:
                                        value_198 = local_t2p_l808_fcfd6368a8_142
                                        value_199 = "null"
                                        value_200 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_199,))
                                        _stmt_stack[-1].append(value_200)
                                        value_201 = _storage._equal_e18b50ad06c684(value_198, value_200)
                                        value_197 = value_201
                                    if value_197:
                                        def value_202():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 6
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_202()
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
                                    value_203 = local_t2p_l809_89e6ac0d34_143
                                    value_204 = value_203 == 38
                                    value_205 = value_204
                                    if value_204:
                                        value_206 = local_t2p_l808_fcfd6368a8_142
                                        value_207 = "any"
                                        value_208 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_207,))
                                        _stmt_stack[-1].append(value_208)
                                        value_209 = _storage._equal_e18b50ad06c684(value_206, value_208)
                                        value_205 = value_209
                                    if value_205:
                                        def value_210():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 7
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_210()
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
                                    value_211 = local_t2p_l809_89e6ac0d34_143
                                    value_212 = value_211 == 38
                                    value_213 = value_212
                                    if value_212:
                                        value_214 = local_t2p_l808_fcfd6368a8_142
                                        value_215 = "unknown"
                                        value_216 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_215,))
                                        _stmt_stack[-1].append(value_216)
                                        value_217 = _storage._equal_e18b50ad06c684(value_214, value_216)
                                        value_213 = value_217
                                    if value_213:
                                        def value_218():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 8
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_218()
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
                                    value_219 = local_t2p_l809_89e6ac0d34_143
                                    value_220 = value_219 == 38
                                    value_221 = value_220
                                    if value_220:
                                        value_222 = local_t2p_l808_fcfd6368a8_142
                                        value_223 = "never"
                                        value_224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_223,))
                                        _stmt_stack[-1].append(value_224)
                                        value_225 = _storage._equal_e18b50ad06c684(value_222, value_224)
                                        value_221 = value_225
                                    if value_221:
                                        def value_226():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 9
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_226()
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
                                    value_227 = local_t2p_l809_89e6ac0d34_143
                                    value_228 = value_227 == 38
                                    value_229 = value_228
                                    if value_228:
                                        value_230 = local_t2p_l808_fcfd6368a8_142
                                        value_231 = "void"
                                        value_232 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_231,))
                                        _stmt_stack[-1].append(value_232)
                                        value_233 = _storage._equal_e18b50ad06c684(value_230, value_232)
                                        value_229 = value_233
                                    if value_229:
                                        def value_234():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 10
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_234()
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
                                    value_235 = local_t2p_l809_89e6ac0d34_143
                                    value_236 = value_235 == 38
                                    value_237 = value_236
                                    if value_236:
                                        value_238 = local_t2p_l808_fcfd6368a8_142
                                        value_239 = "nan"
                                        value_240 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_239,))
                                        _stmt_stack[-1].append(value_240)
                                        value_241 = _storage._equal_e18b50ad06c684(value_238, value_240)
                                        value_237 = value_241
                                    if value_237:
                                        def value_242():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 11
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_242()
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
                                    value_243 = local_t2p_l809_89e6ac0d34_143
                                    value_244 = value_243 == 38
                                    value_245 = value_244
                                    if value_244:
                                        value_246 = local_t2p_l808_fcfd6368a8_142
                                        value_247 = "date"
                                        value_248 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_247,))
                                        _stmt_stack[-1].append(value_248)
                                        value_249 = _storage._equal_e18b50ad06c684(value_246, value_248)
                                        value_245 = value_249
                                    if value_245:
                                        def value_250():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 12
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_250()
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
                                    value_251 = local_t2p_l809_89e6ac0d34_143
                                    value_252 = value_251 == 38
                                    value_253 = value_252
                                    if value_252:
                                        value_254 = local_t2p_l808_fcfd6368a8_142
                                        value_255 = "object"
                                        value_256 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_255,))
                                        _stmt_stack[-1].append(value_256)
                                        value_257 = _storage._equal_e18b50ad06c684(value_254, value_256)
                                        value_253 = value_257
                                    if value_253:
                                        def value_258():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 13
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_258()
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
                                    value_259 = local_t2p_l809_89e6ac0d34_143
                                    value_260 = value_259 == 38
                                    value_261 = value_260
                                    if value_260:
                                        value_262 = local_t2p_l808_fcfd6368a8_142
                                        value_263 = "optional"
                                        value_264 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_263,))
                                        _stmt_stack[-1].append(value_264)
                                        value_265 = _storage._equal_e18b50ad06c684(value_262, value_264)
                                        value_261 = value_265
                                    if value_261:
                                        def value_266():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 14
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_266()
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
                                    value_267 = local_t2p_l809_89e6ac0d34_143
                                    value_268 = value_267 == 38
                                    value_269 = value_268
                                    if value_268:
                                        value_270 = local_t2p_l808_fcfd6368a8_142
                                        value_271 = "nullable"
                                        value_272 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_271,))
                                        _stmt_stack[-1].append(value_272)
                                        value_273 = _storage._equal_e18b50ad06c684(value_270, value_272)
                                        value_269 = value_273
                                    if value_269:
                                        def value_274():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 15
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_274()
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
                                    value_275 = local_t2p_l809_89e6ac0d34_143
                                    value_276 = value_275 == 38
                                    value_277 = value_276
                                    if value_276:
                                        value_278 = local_t2p_l808_fcfd6368a8_142
                                        value_279 = "array"
                                        value_280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_279,))
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = _storage._equal_e18b50ad06c684(value_278, value_280)
                                        value_277 = value_281
                                    if value_277:
                                        def value_282():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 16
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_282()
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
                                    value_283 = local_t2p_l809_89e6ac0d34_143
                                    value_284 = value_283 == 38
                                    value_285 = value_284
                                    if value_284:
                                        value_286 = local_t2p_l808_fcfd6368a8_142
                                        value_287 = "literal"
                                        value_288 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_287,))
                                        _stmt_stack[-1].append(value_288)
                                        value_289 = _storage._equal_e18b50ad06c684(value_286, value_288)
                                        value_285 = value_289
                                    if value_285:
                                        def value_290():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 17
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_290()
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
                                    value_291 = local_t2p_l809_89e6ac0d34_143
                                    value_292 = value_291 == 38
                                    value_293 = value_292
                                    if value_292:
                                        value_294 = local_t2p_l808_fcfd6368a8_142
                                        value_295 = "enum"
                                        value_296 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_295,))
                                        _stmt_stack[-1].append(value_296)
                                        value_297 = _storage._equal_e18b50ad06c684(value_294, value_296)
                                        value_293 = value_297
                                    if value_293:
                                        def value_298():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 18
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_298()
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
                                    value_299 = local_t2p_l809_89e6ac0d34_143
                                    value_300 = value_299 == 38
                                    value_301 = value_300
                                    if value_300:
                                        value_302 = local_t2p_l808_fcfd6368a8_142
                                        value_303 = "readonly"
                                        value_304 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_303,))
                                        _stmt_stack[-1].append(value_304)
                                        value_305 = _storage._equal_e18b50ad06c684(value_302, value_304)
                                        value_301 = value_305
                                    if value_301:
                                        def value_306():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 19
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_306()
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
                                    value_307 = local_t2p_l809_89e6ac0d34_143
                                    value_308 = value_307 == 38
                                    value_309 = value_308
                                    if value_308:
                                        value_310 = local_t2p_l808_fcfd6368a8_142
                                        value_311 = "success"
                                        value_312 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_311,))
                                        _stmt_stack[-1].append(value_312)
                                        value_313 = _storage._equal_e18b50ad06c684(value_310, value_312)
                                        value_309 = value_313
                                    if value_309:
                                        def value_314():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 20
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_314()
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
                                    value_315 = local_t2p_l809_89e6ac0d34_143
                                    value_316 = value_315 == 38
                                    value_317 = value_316
                                    if value_316:
                                        value_318 = local_t2p_l808_fcfd6368a8_142
                                        value_319 = "default"
                                        value_320 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_319,))
                                        _stmt_stack[-1].append(value_320)
                                        value_321 = _storage._equal_e18b50ad06c684(value_318, value_320)
                                        value_317 = value_321
                                    if value_317:
                                        def value_322():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 21
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_322()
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
                                    value_323 = local_t2p_l809_89e6ac0d34_143
                                    value_324 = value_323 == 38
                                    value_325 = value_324
                                    if value_324:
                                        value_326 = local_t2p_l808_fcfd6368a8_142
                                        value_327 = "prefault"
                                        value_328 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_327,))
                                        _stmt_stack[-1].append(value_328)
                                        value_329 = _storage._equal_e18b50ad06c684(value_326, value_328)
                                        value_325 = value_329
                                    if value_325:
                                        def value_330():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 22
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_330()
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
                                    value_331 = local_t2p_l809_89e6ac0d34_143
                                    value_332 = value_331 == 38
                                    value_333 = value_332
                                    if value_332:
                                        value_334 = local_t2p_l808_fcfd6368a8_142
                                        value_335 = "nonoptional"
                                        value_336 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_335,))
                                        _stmt_stack[-1].append(value_336)
                                        value_337 = _storage._equal_e18b50ad06c684(value_334, value_336)
                                        value_333 = value_337
                                    if value_333:
                                        def value_338():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 23
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_338()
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
                                    value_339 = local_t2p_l809_89e6ac0d34_143
                                    value_340 = value_339 == 38
                                    value_341 = value_340
                                    if value_340:
                                        value_342 = local_t2p_l808_fcfd6368a8_142
                                        value_343 = "tuple"
                                        value_344 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_343,))
                                        _stmt_stack[-1].append(value_344)
                                        value_345 = _storage._equal_e18b50ad06c684(value_342, value_344)
                                        value_341 = value_345
                                    if value_341:
                                        def value_346():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 24
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_346()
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
                                    value_347 = local_t2p_l809_89e6ac0d34_143
                                    value_348 = value_347 == 38
                                    value_349 = value_348
                                    if value_348:
                                        value_350 = local_t2p_l808_fcfd6368a8_142
                                        value_351 = "union"
                                        value_352 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_351,))
                                        _stmt_stack[-1].append(value_352)
                                        value_353 = _storage._equal_e18b50ad06c684(value_350, value_352)
                                        value_349 = value_353
                                    if value_349:
                                        def value_354():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 25
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_354()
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
                                    value_355 = local_t2p_l809_89e6ac0d34_143
                                    value_356 = value_355 == 38
                                    value_357 = value_356
                                    if value_356:
                                        value_358 = local_t2p_l808_fcfd6368a8_142
                                        value_359 = "intersection"
                                        value_360 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_359,))
                                        _stmt_stack[-1].append(value_360)
                                        value_361 = _storage._equal_e18b50ad06c684(value_358, value_360)
                                        value_357 = value_361
                                    if value_357:
                                        def value_362():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 26
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_362()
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
                                    value_363 = local_t2p_l809_89e6ac0d34_143
                                    value_364 = value_363 == 38
                                    value_365 = value_364
                                    if value_364:
                                        value_366 = local_t2p_l808_fcfd6368a8_142
                                        value_367 = "record"
                                        value_368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_367,))
                                        _stmt_stack[-1].append(value_368)
                                        value_369 = _storage._equal_e18b50ad06c684(value_366, value_368)
                                        value_365 = value_369
                                    if value_365:
                                        def value_370():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 27
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_370()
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
                                    value_371 = local_t2p_l809_89e6ac0d34_143
                                    value_372 = value_371 == 38
                                    value_373 = value_372
                                    if value_372:
                                        value_374 = local_t2p_l808_fcfd6368a8_142
                                        value_375 = "map"
                                        value_376 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_375,))
                                        _stmt_stack[-1].append(value_376)
                                        value_377 = _storage._equal_e18b50ad06c684(value_374, value_376)
                                        value_373 = value_377
                                    if value_373:
                                        def value_378():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 28
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_378()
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
                                    value_379 = local_t2p_l809_89e6ac0d34_143
                                    value_380 = value_379 == 38
                                    value_381 = value_380
                                    if value_380:
                                        value_382 = local_t2p_l808_fcfd6368a8_142
                                        value_383 = "set"
                                        value_384 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_383,))
                                        _stmt_stack[-1].append(value_384)
                                        value_385 = _storage._equal_e18b50ad06c684(value_382, value_384)
                                        value_381 = value_385
                                    if value_381:
                                        def value_386():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 29
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_386()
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
                                    value_387 = local_t2p_l809_89e6ac0d34_143
                                    value_388 = value_387 == 38
                                    value_389 = value_388
                                    if value_388:
                                        value_390 = local_t2p_l808_fcfd6368a8_142
                                        value_391 = "file"
                                        value_392 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_391,))
                                        _stmt_stack[-1].append(value_392)
                                        value_393 = _storage._equal_e18b50ad06c684(value_390, value_392)
                                        value_389 = value_393
                                    if value_389:
                                        def value_394():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 30
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_394()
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
                                    value_395 = local_t2p_l809_89e6ac0d34_143
                                    value_396 = value_395 == 38
                                    value_397 = value_396
                                    if value_396:
                                        value_398 = local_t2p_l808_fcfd6368a8_142
                                        value_399 = "template_literal"
                                        value_400 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_399,))
                                        _stmt_stack[-1].append(value_400)
                                        value_401 = _storage._equal_e18b50ad06c684(value_398, value_400)
                                        value_397 = value_401
                                    if value_397:
                                        def value_402():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 31
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_402()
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
                                    value_403 = local_t2p_l809_89e6ac0d34_143
                                    value_404 = value_403 == 38
                                    value_405 = value_404
                                    if value_404:
                                        value_406 = local_t2p_l808_fcfd6368a8_142
                                        value_407 = "lazy"
                                        value_408 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_407,))
                                        _stmt_stack[-1].append(value_408)
                                        value_409 = _storage._equal_e18b50ad06c684(value_406, value_408)
                                        value_405 = value_409
                                    if value_405:
                                        def value_410():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 32
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_410()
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
                                    value_411 = local_t2p_l809_89e6ac0d34_143
                                    value_412 = value_411 == 38
                                    value_413 = value_412
                                    if value_412:
                                        value_414 = local_t2p_l808_fcfd6368a8_142
                                        value_415 = "pipe"
                                        value_416 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_415,))
                                        _stmt_stack[-1].append(value_416)
                                        value_417 = _storage._equal_e18b50ad06c684(value_414, value_416)
                                        value_413 = value_417
                                    if value_413:
                                        def value_418():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 33
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_418()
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
                                    value_419 = local_t2p_l809_89e6ac0d34_143
                                    value_420 = value_419 == 38
                                    value_421 = value_420
                                    if value_420:
                                        value_422 = local_t2p_l808_fcfd6368a8_142
                                        value_423 = "custom"
                                        value_424 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_423,))
                                        _stmt_stack[-1].append(value_424)
                                        value_425 = _storage._equal_e18b50ad06c684(value_422, value_424)
                                        value_421 = value_425
                                    if value_421:
                                        def value_426():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 34
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_426()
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
                                    value_427 = local_t2p_l809_89e6ac0d34_143
                                    value_428 = value_427 == 38
                                    value_429 = value_428
                                    if value_428:
                                        value_430 = local_t2p_l808_fcfd6368a8_142
                                        value_431 = "transform"
                                        value_432 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_431,))
                                        _stmt_stack[-1].append(value_432)
                                        value_433 = _storage._equal_e18b50ad06c684(value_430, value_432)
                                        value_429 = value_433
                                    if value_429:
                                        def value_434():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 35
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_434()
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
                                    value_435 = local_t2p_l809_89e6ac0d34_143
                                    value_436 = value_435 == 38
                                    value_437 = value_436
                                    if value_436:
                                        value_438 = local_t2p_l808_fcfd6368a8_142
                                        value_439 = "catch"
                                        value_440 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_439,))
                                        _stmt_stack[-1].append(value_440)
                                        value_441 = _storage._equal_e18b50ad06c684(value_438, value_440)
                                        value_437 = value_441
                                    if value_437:
                                        def value_442():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 36
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_442()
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
                                    value_443 = local_t2p_l809_89e6ac0d34_143
                                    value_444 = value_443 == 38
                                    if value_444:
                                        def value_445():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            try:
                                                local_t2p_l809_89e6ac0d34_143 = 37
                                            finally:
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_445()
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
                                    value_446 = local_t2p_l809_89e6ac0d34_143
                                    value_447 = value_446 <= 0
                                    if value_447:
                                        def value_448():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_449 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:40113")
                                                            _stmt_stack[-1].append(value_449)
                                                            value_450 = _Cell("generateStringCheck")
                                                            _stmt_stack[-1].append(value_450)
                                                            value_451 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_451)
                                                            value_452 = _Cell("function generateStringCheck(doc, ctx, schema, accessor, needsValue = true) {\n    doc.write(`if (typeof ${accessor} !== \"string\") return INVALID;`);\n    // z.email() carries its format on the def, z.string().email() in def.checks; both route here so the format table has no second copy to drift from.\n    const def = schema._zod.def;\n    if (def.format === undefined)\n        return accessor;\n    return generateStringFormatCheck(doc, ctx, def, accessor, needsValue);\n}")
                                                            _stmt_stack[-1].append(value_452)
                                                            value_453 = _Cell(True)
                                                            _stmt_stack[-1].append(value_453)
                                                            value_454 = _Cell(True)
                                                            _stmt_stack[-1].append(value_454)
                                                            def value_455():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_455()
                                                                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_6871d386c1), (state, ))
                                                            value_456 = _roots.keep(value_455())
                                                            value_457 = _Cell(value_456)
                                                            _stmt_stack[-1].append(value_457)
                                                            value_458 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_449, value_450, value_451, value_452, value_453, value_454, value_457)
                                                            _stmt_stack[-1].append(value_458)
                                                            value_459 = _Cell(value_458)
                                                            _stmt_stack[-1].append(value_459)
                                                            value_460 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_460)
                                                            value_461 = _Cell(value_460)
                                                            _stmt_stack[-1].append(value_461)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_462 = local_t2p_l794_27b0d47a26_3.get()
                                                                    _stmt_stack[-1].append(value_462)
                                                                    value_463 = _Cell(value_462)
                                                                    _stmt_stack[-1].append(value_463)
                                                                    value_464 = local_t2p_l795_04ea3e215e_4.get()
                                                                    _stmt_stack[-1].append(value_464)
                                                                    value_465 = _Cell(value_464)
                                                                    _stmt_stack[-1].append(value_465)
                                                                    value_466 = local_t2p_l796_5bc983b448_5.get()
                                                                    _stmt_stack[-1].append(value_466)
                                                                    value_467 = _Cell(value_466)
                                                                    _stmt_stack[-1].append(value_467)
                                                                    value_468 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    _stmt_stack[-1].append(value_468)
                                                                    value_469 = _Cell(value_468)
                                                                    _stmt_stack[-1].append(value_469)
                                                                    value_470 = local_t2p_l803_d977491218_30.get()
                                                                    _stmt_stack[-1].append(value_470)
                                                                    value_471 = _Cell(value_470)
                                                                    _stmt_stack[-1].append(value_471)
                                                                    value_472 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_471)
                                                                    _stmt_stack[-1].append(value_472)
                                                                    value_473 = _Cell(value_472)
                                                                    _stmt_stack[-1].append(value_473)
                                                                    value_474 = _roots.keep(_Vector([value_463, value_465, value_467, value_469, value_473], 5))
                                                                    local_t2p_l810_81e3dd0f30_474 = _roots.bind(_Cell(value_474))
                                                                value_476 = _roots.keep(local_t2p_l810_81e3dd0f30_474)
                                                                value_477 = value_476
                                                            value_478 = _Cell(value_477)
                                                            _stmt_stack[-1].append(value_478)
                                                            value_479 = _Cell("generateStringCheck")
                                                            _stmt_stack[-1].append(value_479)
                                                            value_480 = _Cell(True)
                                                            _stmt_stack[-1].append(value_480)
                                                            value_481 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_459, value_461, value_478, value_479, value_480)
                                                            _stmt_stack[-1].append(value_481)
                                                            local_t2p_l811_dbc73851c1_481 = value_481
                                                            _roots.scopes[-1].append(local_t2p_l811_dbc73851c1_481)
                                                        with _roots.heap.statement_context:
                                                            value_483 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_483)
                                                            value_484 = _Cell(value_483)
                                                            _stmt_stack[-1].append(value_484)
                                                            value_485 = local_t2p_l811_dbc73851c1_481
                                                            value_486 = _Cell(value_485)
                                                            _stmt_stack[-1].append(value_486)
                                                            value_487 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_484, value_486)
                                                        value_488 = local_t2p_l811_dbc73851c1_481
                                                        value_489 = value_488
                                                    value_490 = _roots.keep(value_489)
                                            _stmt_stack.append([])
                                            try:
                                                value_491 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_491)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_491, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_448()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_492 = local_t2p_l809_89e6ac0d34_143
                                    value_493 = value_492 <= 1
                                    if value_493:
                                        def value_494():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_495 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:40583")
                                                            _stmt_stack[-1].append(value_495)
                                                            value_496 = _Cell("generateNumberCheck")
                                                            _stmt_stack[-1].append(value_496)
                                                            value_497 = _Cell(3.0)
                                                            _stmt_stack[-1].append(value_497)
                                                            value_498 = _Cell("function generateNumberCheck(doc, schema, accessor) {\n    // Runtime z.number() rejects NaN and ±Infinity. Number.isFinite covers both.\n    doc.write(`if (typeof ${accessor} !== \"number\" || !Number.isFinite(${accessor})) return INVALID;`);\n    // Mini factories like z.int(), z.int32(), z.uint32(), z.float32() bake a number_format check into the schema def itself (not into def.checks). Apply the same constraint here.\n    const def = schema._zod.def;\n    if (def.check === \"number_format\" && def.format) {\n        generateNumberFormatCheck(doc, { format: def.format }, accessor);\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_498)
                                                            value_499 = _Cell(True)
                                                            _stmt_stack[-1].append(value_499)
                                                            value_500 = _Cell(True)
                                                            _stmt_stack[-1].append(value_500)
                                                            def value_501():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_501()
                                                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_2bfc32315b), (state, ))
                                                            value_502 = _roots.keep(value_501())
                                                            value_503 = _Cell(value_502)
                                                            _stmt_stack[-1].append(value_503)
                                                            value_504 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_495, value_496, value_497, value_498, value_499, value_500, value_503)
                                                            _stmt_stack[-1].append(value_504)
                                                            value_505 = _Cell(value_504)
                                                            _stmt_stack[-1].append(value_505)
                                                            value_506 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_506)
                                                            value_507 = _Cell(value_506)
                                                            _stmt_stack[-1].append(value_507)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_508 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_509 = _Cell(value_508)
                                                                    value_510 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_511 = _Cell(value_510)
                                                                    value_512 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_513 = _Cell(value_512)
                                                                    value_514 = _Vector([value_509, value_511, value_513], 3)
                                                                    local_t2p_l812_8be75d12a9_514 = _roots.bind(_Cell(value_514))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_516 = _roots.keep(local_t2p_l812_8be75d12a9_514)
                                                                value_517 = value_516
                                                            value_518 = _Cell(value_517)
                                                            _stmt_stack[-1].append(value_518)
                                                            value_519 = _Cell("generateNumberCheck")
                                                            _stmt_stack[-1].append(value_519)
                                                            value_520 = _Cell(True)
                                                            _stmt_stack[-1].append(value_520)
                                                            value_521 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_505, value_507, value_518, value_519, value_520)
                                                            _stmt_stack[-1].append(value_521)
                                                            local_t2p_l813_c80be2be52_521 = value_521
                                                            _roots.scopes[-1].append(local_t2p_l813_c80be2be52_521)
                                                        with _roots.heap.statement_context:
                                                            value_523 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_523)
                                                            value_524 = _Cell(value_523)
                                                            _stmt_stack[-1].append(value_524)
                                                            value_525 = local_t2p_l813_c80be2be52_521
                                                            value_526 = _Cell(value_525)
                                                            _stmt_stack[-1].append(value_526)
                                                            value_527 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_524, value_526)
                                                        value_528 = local_t2p_l813_c80be2be52_521
                                                        value_529 = value_528
                                                    value_530 = _roots.keep(value_529)
                                            _stmt_stack.append([])
                                            try:
                                                value_531 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_531)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_531, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_494()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_532 = local_t2p_l809_89e6ac0d34_143
                                    value_533 = value_532 <= 2
                                    if value_533:
                                        def value_534():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_535 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41195")
                                                            _stmt_stack[-1].append(value_535)
                                                            value_536 = _Cell("generateBooleanCheck")
                                                            _stmt_stack[-1].append(value_536)
                                                            value_537 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_537)
                                                            value_538 = _Cell("function generateBooleanCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"boolean\") return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_538)
                                                            value_539 = _Cell(True)
                                                            _stmt_stack[-1].append(value_539)
                                                            value_540 = _Cell(True)
                                                            _stmt_stack[-1].append(value_540)
                                                            def value_541():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_541()
                                                                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_d83ad1d60e), (state, ))
                                                            value_542 = _roots.keep(value_541())
                                                            value_543 = _Cell(value_542)
                                                            _stmt_stack[-1].append(value_543)
                                                            value_544 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_535, value_536, value_537, value_538, value_539, value_540, value_543)
                                                            _stmt_stack[-1].append(value_544)
                                                            value_545 = _Cell(value_544)
                                                            _stmt_stack[-1].append(value_545)
                                                            value_546 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_546)
                                                            value_547 = _Cell(value_546)
                                                            _stmt_stack[-1].append(value_547)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_548 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_549 = _Cell(value_548)
                                                                    value_550 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_551 = _Cell(value_550)
                                                                    value_552 = _Vector([value_549, value_551], 2)
                                                                    local_t2p_l814_96e50a172b_552 = _roots.bind(_Cell(value_552))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_554 = _roots.keep(local_t2p_l814_96e50a172b_552)
                                                                value_555 = value_554
                                                            value_556 = _Cell(value_555)
                                                            _stmt_stack[-1].append(value_556)
                                                            value_557 = _Cell("generateBooleanCheck")
                                                            _stmt_stack[-1].append(value_557)
                                                            value_558 = _Cell(True)
                                                            _stmt_stack[-1].append(value_558)
                                                            value_559 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_545, value_547, value_556, value_557, value_558)
                                                            _stmt_stack[-1].append(value_559)
                                                            local_t2p_l815_2b5c5f8886_559 = value_559
                                                            _roots.scopes[-1].append(local_t2p_l815_2b5c5f8886_559)
                                                        with _roots.heap.statement_context:
                                                            value_561 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_561)
                                                            value_562 = _Cell(value_561)
                                                            _stmt_stack[-1].append(value_562)
                                                            value_563 = local_t2p_l815_2b5c5f8886_559
                                                            value_564 = _Cell(value_563)
                                                            _stmt_stack[-1].append(value_564)
                                                            value_565 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_562, value_564)
                                                        value_566 = local_t2p_l815_2b5c5f8886_559
                                                        value_567 = value_566
                                                    value_568 = _roots.keep(value_567)
                                            _stmt_stack.append([])
                                            try:
                                                value_569 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_569)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_569, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_534()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_570 = local_t2p_l809_89e6ac0d34_143
                                    value_571 = value_570 <= 3
                                    if value_571:
                                        def value_572():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_573 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41337")
                                                            _stmt_stack[-1].append(value_573)
                                                            value_574 = _Cell("generateBigIntCheck")
                                                            _stmt_stack[-1].append(value_574)
                                                            value_575 = _Cell(3.0)
                                                            _stmt_stack[-1].append(value_575)
                                                            value_576 = _Cell("function generateBigIntCheck(doc, schema, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"bigint\") return INVALID;`);\n    // Handle bigint format (int64, uint64) directly on the schema def\n    const def = schema._zod.def;\n    if (def.format) {\n        switch (def.format) {\n            case \"int64\":\n                doc.write(`if (${accessor} < -9223372036854775808n || ${accessor} > 9223372036854775807n) return INVALID;`);\n                break;\n            case \"uint64\":\n                doc.write(`if (${accessor} < 0n || ${accessor} > 18446744073709551615n) return INVALID;`);\n                break;\n        }\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_576)
                                                            value_577 = _Cell(True)
                                                            _stmt_stack[-1].append(value_577)
                                                            value_578 = _Cell(True)
                                                            _stmt_stack[-1].append(value_578)
                                                            def value_579():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_579()
                                                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_57d50acb79), (state, ))
                                                            value_580 = _roots.keep(value_579())
                                                            value_581 = _Cell(value_580)
                                                            _stmt_stack[-1].append(value_581)
                                                            value_582 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_573, value_574, value_575, value_576, value_577, value_578, value_581)
                                                            _stmt_stack[-1].append(value_582)
                                                            value_583 = _Cell(value_582)
                                                            _stmt_stack[-1].append(value_583)
                                                            value_584 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_584)
                                                            value_585 = _Cell(value_584)
                                                            _stmt_stack[-1].append(value_585)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_586 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_587 = _Cell(value_586)
                                                                    value_588 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_589 = _Cell(value_588)
                                                                    value_590 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_591 = _Cell(value_590)
                                                                    value_592 = _Vector([value_587, value_589, value_591], 3)
                                                                    local_t2p_l816_7a38bb7514_592 = _roots.bind(_Cell(value_592))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_594 = _roots.keep(local_t2p_l816_7a38bb7514_592)
                                                                value_595 = value_594
                                                            value_596 = _Cell(value_595)
                                                            _stmt_stack[-1].append(value_596)
                                                            value_597 = _Cell("generateBigIntCheck")
                                                            _stmt_stack[-1].append(value_597)
                                                            value_598 = _Cell(True)
                                                            _stmt_stack[-1].append(value_598)
                                                            value_599 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_583, value_585, value_596, value_597, value_598)
                                                            _stmt_stack[-1].append(value_599)
                                                            local_t2p_l817_3c945fe32a_599 = value_599
                                                            _roots.scopes[-1].append(local_t2p_l817_3c945fe32a_599)
                                                        with _roots.heap.statement_context:
                                                            value_601 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_601)
                                                            value_602 = _Cell(value_601)
                                                            _stmt_stack[-1].append(value_602)
                                                            value_603 = local_t2p_l817_3c945fe32a_599
                                                            value_604 = _Cell(value_603)
                                                            _stmt_stack[-1].append(value_604)
                                                            value_605 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_602, value_604)
                                                        value_606 = local_t2p_l817_3c945fe32a_599
                                                        value_607 = value_606
                                                    value_608 = _roots.keep(value_607)
                                            _stmt_stack.append([])
                                            try:
                                                value_609 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_609)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_609, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_572()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_610 = local_t2p_l809_89e6ac0d34_143
                                    value_611 = value_610 <= 4
                                    if value_611:
                                        def value_612():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_613 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:41988")
                                                            _stmt_stack[-1].append(value_613)
                                                            value_614 = _Cell("generateSymbolCheck")
                                                            _stmt_stack[-1].append(value_614)
                                                            value_615 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_615)
                                                            value_616 = _Cell("function generateSymbolCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"symbol\") return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_616)
                                                            value_617 = _Cell(True)
                                                            _stmt_stack[-1].append(value_617)
                                                            value_618 = _Cell(True)
                                                            _stmt_stack[-1].append(value_618)
                                                            def value_619():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_619()
                                                                return _Function(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c, invoke, clone, state._function_code(unit_b0a1f694f5e0.fn____npm_cache_packages_e149b34141797f1bdf_8945fb0d4c), (state, ))
                                                            value_620 = _roots.keep(value_619())
                                                            value_621 = _Cell(value_620)
                                                            _stmt_stack[-1].append(value_621)
                                                            value_622 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_613, value_614, value_615, value_616, value_617, value_618, value_621)
                                                            _stmt_stack[-1].append(value_622)
                                                            value_623 = _Cell(value_622)
                                                            _stmt_stack[-1].append(value_623)
                                                            value_624 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_624)
                                                            value_625 = _Cell(value_624)
                                                            _stmt_stack[-1].append(value_625)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_626 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_627 = _Cell(value_626)
                                                                    value_628 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_629 = _Cell(value_628)
                                                                    value_630 = _Vector([value_627, value_629], 2)
                                                                    local_t2p_l818_9c61db4393_630 = _roots.bind(_Cell(value_630))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_632 = _roots.keep(local_t2p_l818_9c61db4393_630)
                                                                value_633 = value_632
                                                            value_634 = _Cell(value_633)
                                                            _stmt_stack[-1].append(value_634)
                                                            value_635 = _Cell("generateSymbolCheck")
                                                            _stmt_stack[-1].append(value_635)
                                                            value_636 = _Cell(True)
                                                            _stmt_stack[-1].append(value_636)
                                                            value_637 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_623, value_625, value_634, value_635, value_636)
                                                            _stmt_stack[-1].append(value_637)
                                                            local_t2p_l819_ac1b72ef0e_637 = value_637
                                                            _roots.scopes[-1].append(local_t2p_l819_ac1b72ef0e_637)
                                                        with _roots.heap.statement_context:
                                                            value_639 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_639)
                                                            value_640 = _Cell(value_639)
                                                            _stmt_stack[-1].append(value_640)
                                                            value_641 = local_t2p_l819_ac1b72ef0e_637
                                                            value_642 = _Cell(value_641)
                                                            _stmt_stack[-1].append(value_642)
                                                            value_643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_640, value_642)
                                                        value_644 = local_t2p_l819_ac1b72ef0e_637
                                                        value_645 = value_644
                                                    value_646 = _roots.keep(value_645)
                                            _stmt_stack.append([])
                                            try:
                                                value_647 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_647)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_647, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_612()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_648 = local_t2p_l809_89e6ac0d34_143
                                    value_649 = value_648 <= 5
                                    if value_649:
                                        def value_650():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_651 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42128")
                                                            _stmt_stack[-1].append(value_651)
                                                            value_652 = _Cell("generateUndefinedCheck")
                                                            _stmt_stack[-1].append(value_652)
                                                            value_653 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_653)
                                                            value_654 = _Cell("function generateUndefinedCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_654)
                                                            value_655 = _Cell(True)
                                                            _stmt_stack[-1].append(value_655)
                                                            value_656 = _Cell(True)
                                                            _stmt_stack[-1].append(value_656)
                                                            def value_657():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_657()
                                                                return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_8913fc124d), (state, ))
                                                            value_658 = _roots.keep(value_657())
                                                            value_659 = _Cell(value_658)
                                                            _stmt_stack[-1].append(value_659)
                                                            value_660 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_651, value_652, value_653, value_654, value_655, value_656, value_659)
                                                            _stmt_stack[-1].append(value_660)
                                                            value_661 = _Cell(value_660)
                                                            _stmt_stack[-1].append(value_661)
                                                            value_662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_662)
                                                            value_663 = _Cell(value_662)
                                                            _stmt_stack[-1].append(value_663)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_664 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_665 = _Cell(value_664)
                                                                    value_666 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_667 = _Cell(value_666)
                                                                    value_668 = _Vector([value_665, value_667], 2)
                                                                    local_t2p_l820_155c17c366_668 = _roots.bind(_Cell(value_668))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_670 = _roots.keep(local_t2p_l820_155c17c366_668)
                                                                value_671 = value_670
                                                            value_672 = _Cell(value_671)
                                                            _stmt_stack[-1].append(value_672)
                                                            value_673 = _Cell("generateUndefinedCheck")
                                                            _stmt_stack[-1].append(value_673)
                                                            value_674 = _Cell(True)
                                                            _stmt_stack[-1].append(value_674)
                                                            value_675 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_661, value_663, value_672, value_673, value_674)
                                                            _stmt_stack[-1].append(value_675)
                                                            local_t2p_l821_1fd1a58e33_675 = value_675
                                                            _roots.scopes[-1].append(local_t2p_l821_1fd1a58e33_675)
                                                        with _roots.heap.statement_context:
                                                            value_677 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_677)
                                                            value_678 = _Cell(value_677)
                                                            _stmt_stack[-1].append(value_678)
                                                            value_679 = local_t2p_l821_1fd1a58e33_675
                                                            value_680 = _Cell(value_679)
                                                            _stmt_stack[-1].append(value_680)
                                                            value_681 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_678, value_680)
                                                        value_682 = local_t2p_l821_1fd1a58e33_675
                                                        value_683 = value_682
                                                    value_684 = _roots.keep(value_683)
                                            _stmt_stack.append([])
                                            try:
                                                value_685 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_685)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_685, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_650()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_686 = local_t2p_l809_89e6ac0d34_143
                                    value_687 = value_686 <= 6
                                    if value_687:
                                        def value_688():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_689 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42265")
                                                            _stmt_stack[-1].append(value_689)
                                                            value_690 = _Cell("generateNullCheck")
                                                            _stmt_stack[-1].append(value_690)
                                                            value_691 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_691)
                                                            value_692 = _Cell("function generateNullCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== null) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_692)
                                                            value_693 = _Cell(True)
                                                            _stmt_stack[-1].append(value_693)
                                                            value_694 = _Cell(True)
                                                            _stmt_stack[-1].append(value_694)
                                                            def value_695():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_695()
                                                                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_a8166305be), (state, ))
                                                            value_696 = _roots.keep(value_695())
                                                            value_697 = _Cell(value_696)
                                                            _stmt_stack[-1].append(value_697)
                                                            value_698 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_689, value_690, value_691, value_692, value_693, value_694, value_697)
                                                            _stmt_stack[-1].append(value_698)
                                                            value_699 = _Cell(value_698)
                                                            _stmt_stack[-1].append(value_699)
                                                            value_700 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_700)
                                                            value_701 = _Cell(value_700)
                                                            _stmt_stack[-1].append(value_701)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_702 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_703 = _Cell(value_702)
                                                                    value_704 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_705 = _Cell(value_704)
                                                                    value_706 = _Vector([value_703, value_705], 2)
                                                                    local_t2p_l822_2e65f76d5d_706 = _roots.bind(_Cell(value_706))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_708 = _roots.keep(local_t2p_l822_2e65f76d5d_706)
                                                                value_709 = value_708
                                                            value_710 = _Cell(value_709)
                                                            _stmt_stack[-1].append(value_710)
                                                            value_711 = _Cell("generateNullCheck")
                                                            _stmt_stack[-1].append(value_711)
                                                            value_712 = _Cell(True)
                                                            _stmt_stack[-1].append(value_712)
                                                            value_713 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_699, value_701, value_710, value_711, value_712)
                                                            _stmt_stack[-1].append(value_713)
                                                            local_t2p_l823_f61a35aebc_713 = value_713
                                                            _roots.scopes[-1].append(local_t2p_l823_f61a35aebc_713)
                                                        with _roots.heap.statement_context:
                                                            value_715 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_715)
                                                            value_716 = _Cell(value_715)
                                                            _stmt_stack[-1].append(value_716)
                                                            value_717 = local_t2p_l823_f61a35aebc_713
                                                            value_718 = _Cell(value_717)
                                                            _stmt_stack[-1].append(value_718)
                                                            value_719 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_716, value_718)
                                                        value_720 = local_t2p_l823_f61a35aebc_713
                                                        value_721 = value_720
                                                    value_722 = _roots.keep(value_721)
                                            _stmt_stack.append([])
                                            try:
                                                value_723 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_723)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_723, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_688()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_724 = local_t2p_l809_89e6ac0d34_143
                                    value_725 = value_724 <= 7
                                    if value_725:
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
                                    value_726 = local_t2p_l809_89e6ac0d34_143
                                    value_727 = value_726 <= 8
                                    if value_727:
                                        def value_728():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_729 = local_t2p_l797_4bfa0013d6_6.get()
                                                            local_t2p_l824_24222d541b_729 = value_729
                                                            _roots.scopes[-1].append(local_t2p_l824_24222d541b_729)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_731 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_731)
                                                            value_732 = _Cell(value_731)
                                                            _stmt_stack[-1].append(value_732)
                                                            value_733 = local_t2p_l824_24222d541b_729
                                                            value_734 = _Cell(value_733)
                                                            _stmt_stack[-1].append(value_734)
                                                            value_735 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_732, value_734)
                                                        value_736 = local_t2p_l824_24222d541b_729
                                                        value_737 = value_736
                                                    value_738 = _roots.keep(value_737)
                                            _stmt_stack.append([])
                                            try:
                                                value_739 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_739)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_739, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_728()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_740 = local_t2p_l809_89e6ac0d34_143
                                    value_741 = value_740 <= 9
                                    if value_741:
                                        def value_742():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_743 = local_t2p_l794_27b0d47a26_3.get()
                                                        local_t2p_l825_ee2860b1a6_743 = value_743
                                                        _roots.scopes[-1].append(local_t2p_l825_ee2860b1a6_743)
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    with _roots.heap.statement_context:
                                                        value_745 = local_t2p_l825_ee2860b1a6_743
                                                        value_746 = _Cell(value_745)
                                                        _stmt_stack[-1].append(value_746)
                                                        value_747 = "write"
                                                        value_748 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_747,))
                                                        _stmt_stack[-1].append(value_748)
                                                        value_749 = _Cell(value_748)
                                                        _stmt_stack[-1].append(value_749)
                                                        value_750 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_746, value_749)
                                                        _stmt_stack[-1].append(value_750)
                                                        local_t2p_l826_eb84f48600_750 = value_750
                                                        _roots.scopes[-1].append(local_t2p_l826_eb84f48600_750)
                                                    with _roots.heap.statement_context:
                                                        value_752 = local_t2p_l825_ee2860b1a6_743
                                                        value_753 = _Cell(value_752)
                                                        _stmt_stack[-1].append(value_753)
                                                        value_754 = local_t2p_l826_eb84f48600_750
                                                        value_755 = _Cell(value_754)
                                                        _stmt_stack[-1].append(value_755)
                                                        value_756 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_753, value_755)
                                                        _stmt_stack[-1].append(value_756)
                                                        local_t2p_l827_cb9fe9de61_756 = value_756
                                                        _roots.scopes[-1].append(local_t2p_l827_cb9fe9de61_756)
                                                    value_758 = local_t2p_l827_cb9fe9de61_756
                                                    value_759 = _Cell(value_758)
                                                    _stmt_stack[-1].append(value_759)
                                                    value_760 = local_t2p_l825_ee2860b1a6_743
                                                    value_761 = _Cell(value_760)
                                                    _stmt_stack[-1].append(value_761)
                                                    value_762 = local_t2p_l826_eb84f48600_750
                                                    value_763 = _Cell(value_762)
                                                    _stmt_stack[-1].append(value_763)
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_764 = "return INVALID;"
                                                            value_765 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_764,))
                                                            value_766 = _Cell(value_765)
                                                            value_767 = _Vector([value_766], 1)
                                                            local_t2p_l828_23cbb029ff_767 = _roots.bind(_Cell(value_767))
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        value_769 = _roots.keep(local_t2p_l828_23cbb029ff_767)
                                                        value_770 = value_769
                                                    value_771 = _Cell(value_770)
                                                    _stmt_stack[-1].append(value_771)
                                                    value_772 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_759, value_761, value_763, value_771)
                                                    _stmt_stack[-1].append(value_772)
                                                    value_773 = value_772
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_774 = local_t2p_l797_4bfa0013d6_6.get()
                                                            local_t2p_l829_99e41982d7_774 = value_774
                                                            _roots.scopes[-1].append(local_t2p_l829_99e41982d7_774)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_776 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_776)
                                                            value_777 = _Cell(value_776)
                                                            _stmt_stack[-1].append(value_777)
                                                            value_778 = local_t2p_l829_99e41982d7_774
                                                            value_779 = _Cell(value_778)
                                                            _stmt_stack[-1].append(value_779)
                                                            value_780 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_777, value_779)
                                                        value_781 = local_t2p_l829_99e41982d7_774
                                                        value_782 = value_781
                                                    value_783 = _roots.keep(value_782)
                                            _stmt_stack.append([])
                                            try:
                                                value_784 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_784)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_784, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_742()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_785 = local_t2p_l809_89e6ac0d34_143
                                    value_786 = value_785 <= 10
                                    if value_786:
                                        def value_787():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_788 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42392")
                                                            _stmt_stack[-1].append(value_788)
                                                            value_789 = _Cell("generateVoidCheck")
                                                            _stmt_stack[-1].append(value_789)
                                                            value_790 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_790)
                                                            value_791 = _Cell("function generateVoidCheck(doc, accessor) {\n    doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_791)
                                                            value_792 = _Cell(True)
                                                            _stmt_stack[-1].append(value_792)
                                                            value_793 = _Cell(True)
                                                            _stmt_stack[-1].append(value_793)
                                                            def value_794():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_794()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_82fd85ee7a), (state, ))
                                                            value_795 = _roots.keep(value_794())
                                                            value_796 = _Cell(value_795)
                                                            _stmt_stack[-1].append(value_796)
                                                            value_797 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_788, value_789, value_790, value_791, value_792, value_793, value_796)
                                                            _stmt_stack[-1].append(value_797)
                                                            value_798 = _Cell(value_797)
                                                            _stmt_stack[-1].append(value_798)
                                                            value_799 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_799)
                                                            value_800 = _Cell(value_799)
                                                            _stmt_stack[-1].append(value_800)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_801 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_802 = _Cell(value_801)
                                                                    value_803 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_804 = _Cell(value_803)
                                                                    value_805 = _Vector([value_802, value_804], 2)
                                                                    local_t2p_l830_503ec3ddf1_805 = _roots.bind(_Cell(value_805))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_807 = _roots.keep(local_t2p_l830_503ec3ddf1_805)
                                                                value_808 = value_807
                                                            value_809 = _Cell(value_808)
                                                            _stmt_stack[-1].append(value_809)
                                                            value_810 = _Cell("generateVoidCheck")
                                                            _stmt_stack[-1].append(value_810)
                                                            value_811 = _Cell(True)
                                                            _stmt_stack[-1].append(value_811)
                                                            value_812 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_798, value_800, value_809, value_810, value_811)
                                                            _stmt_stack[-1].append(value_812)
                                                            local_t2p_l831_ccd751c3fb_812 = value_812
                                                            _roots.scopes[-1].append(local_t2p_l831_ccd751c3fb_812)
                                                        with _roots.heap.statement_context:
                                                            value_814 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_814)
                                                            value_815 = _Cell(value_814)
                                                            _stmt_stack[-1].append(value_815)
                                                            value_816 = local_t2p_l831_ccd751c3fb_812
                                                            value_817 = _Cell(value_816)
                                                            _stmt_stack[-1].append(value_817)
                                                            value_818 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_815, value_817)
                                                        value_819 = local_t2p_l831_ccd751c3fb_812
                                                        value_820 = value_819
                                                    value_821 = _roots.keep(value_820)
                                            _stmt_stack.append([])
                                            try:
                                                value_822 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_822)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_822, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_787()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_823 = local_t2p_l809_89e6ac0d34_143
                                    value_824 = value_823 <= 11
                                    if value_824:
                                        def value_825():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_826 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42524")
                                                            _stmt_stack[-1].append(value_826)
                                                            value_827 = _Cell("generateNaNCheck")
                                                            _stmt_stack[-1].append(value_827)
                                                            value_828 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_828)
                                                            value_829 = _Cell("function generateNaNCheck(doc, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"number\" || !Number.isNaN(${accessor})) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_829)
                                                            value_830 = _Cell(True)
                                                            _stmt_stack[-1].append(value_830)
                                                            value_831 = _Cell(True)
                                                            _stmt_stack[-1].append(value_831)
                                                            def value_832():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_832()
                                                                return _Function(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a, invoke, clone, state._function_code(unit_00ad6fb9aff2.fn____npm_cache_packages_e149b34141797f1bdf_46cbccff3a), (state, ))
                                                            value_833 = _roots.keep(value_832())
                                                            value_834 = _Cell(value_833)
                                                            _stmt_stack[-1].append(value_834)
                                                            value_835 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_826, value_827, value_828, value_829, value_830, value_831, value_834)
                                                            _stmt_stack[-1].append(value_835)
                                                            value_836 = _Cell(value_835)
                                                            _stmt_stack[-1].append(value_836)
                                                            value_837 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_837)
                                                            value_838 = _Cell(value_837)
                                                            _stmt_stack[-1].append(value_838)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_839 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_840 = _Cell(value_839)
                                                                    value_841 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_842 = _Cell(value_841)
                                                                    value_843 = _Vector([value_840, value_842], 2)
                                                                    local_t2p_l832_11000a4a39_843 = _roots.bind(_Cell(value_843))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_845 = _roots.keep(local_t2p_l832_11000a4a39_843)
                                                                value_846 = value_845
                                                            value_847 = _Cell(value_846)
                                                            _stmt_stack[-1].append(value_847)
                                                            value_848 = _Cell("generateNaNCheck")
                                                            _stmt_stack[-1].append(value_848)
                                                            value_849 = _Cell(True)
                                                            _stmt_stack[-1].append(value_849)
                                                            value_850 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_836, value_838, value_847, value_848, value_849)
                                                            _stmt_stack[-1].append(value_850)
                                                            local_t2p_l833_1647a4a6e9_850 = value_850
                                                            _roots.scopes[-1].append(local_t2p_l833_1647a4a6e9_850)
                                                        with _roots.heap.statement_context:
                                                            value_852 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_852)
                                                            value_853 = _Cell(value_852)
                                                            _stmt_stack[-1].append(value_853)
                                                            value_854 = local_t2p_l833_1647a4a6e9_850
                                                            value_855 = _Cell(value_854)
                                                            _stmt_stack[-1].append(value_855)
                                                            value_856 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_853, value_855)
                                                        value_857 = local_t2p_l833_1647a4a6e9_850
                                                        value_858 = value_857
                                                    value_859 = _roots.keep(value_858)
                                            _stmt_stack.append([])
                                            try:
                                                value_860 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_860)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_860, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_825()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_861 = local_t2p_l809_89e6ac0d34_143
                                    value_862 = value_861 <= 12
                                    if value_862:
                                        def value_863():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_864 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42691")
                                                            _stmt_stack[-1].append(value_864)
                                                            value_865 = _Cell("generateDateCheck")
                                                            _stmt_stack[-1].append(value_865)
                                                            value_866 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_866)
                                                            value_867 = _Cell("function generateDateCheck(doc, accessor) {\n    doc.write(`if (!(${accessor} instanceof Date) || Number.isNaN(${accessor}.getTime())) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_867)
                                                            value_868 = _Cell(True)
                                                            _stmt_stack[-1].append(value_868)
                                                            value_869 = _Cell(True)
                                                            _stmt_stack[-1].append(value_869)
                                                            def value_870():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_870()
                                                                return _Function(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3, invoke, clone, state._function_code(unit_d8c8de904049.fn____npm_cache_packages_e149b34141797f1bdf_7343c55af3), (state, ))
                                                            value_871 = _roots.keep(value_870())
                                                            value_872 = _Cell(value_871)
                                                            _stmt_stack[-1].append(value_872)
                                                            value_873 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_864, value_865, value_866, value_867, value_868, value_869, value_872)
                                                            _stmt_stack[-1].append(value_873)
                                                            value_874 = _Cell(value_873)
                                                            _stmt_stack[-1].append(value_874)
                                                            value_875 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_875)
                                                            value_876 = _Cell(value_875)
                                                            _stmt_stack[-1].append(value_876)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_877 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_878 = _Cell(value_877)
                                                                    value_879 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_880 = _Cell(value_879)
                                                                    value_881 = _Vector([value_878, value_880], 2)
                                                                    local_t2p_l834_20f6b72b5c_881 = _roots.bind(_Cell(value_881))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_883 = _roots.keep(local_t2p_l834_20f6b72b5c_881)
                                                                value_884 = value_883
                                                            value_885 = _Cell(value_884)
                                                            _stmt_stack[-1].append(value_885)
                                                            value_886 = _Cell("generateDateCheck")
                                                            _stmt_stack[-1].append(value_886)
                                                            value_887 = _Cell(True)
                                                            _stmt_stack[-1].append(value_887)
                                                            value_888 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_874, value_876, value_885, value_886, value_887)
                                                            _stmt_stack[-1].append(value_888)
                                                            local_t2p_l835_11a38ffe53_888 = value_888
                                                            _roots.scopes[-1].append(local_t2p_l835_11a38ffe53_888)
                                                        with _roots.heap.statement_context:
                                                            value_890 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_890)
                                                            value_891 = _Cell(value_890)
                                                            _stmt_stack[-1].append(value_891)
                                                            value_892 = local_t2p_l835_11a38ffe53_888
                                                            value_893 = _Cell(value_892)
                                                            _stmt_stack[-1].append(value_893)
                                                            value_894 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_891, value_893)
                                                        value_895 = local_t2p_l835_11a38ffe53_888
                                                        value_896 = value_895
                                                    value_897 = _roots.keep(value_896)
                                            _stmt_stack.append([])
                                            try:
                                                value_898 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_898)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_898, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_863()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_899 = local_t2p_l809_89e6ac0d34_143
                                    value_900 = value_899 <= 13
                                    if value_900:
                                        def value_901():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_902 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:42867")
                                                            _stmt_stack[-1].append(value_902)
                                                            value_903 = _Cell("generateObjectCheck")
                                                            _stmt_stack[-1].append(value_903)
                                                            value_904 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_904)
                                                            value_905 = _Cell("function generateObjectCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    // Check that input is a non-null, non-array object\n    doc.write(`if (typeof ${accessor} !== \"object\" || ${accessor} === null || Array.isArray(${accessor})) return INVALID;`);\n    const shape = def.shape;\n    const keys = Object.keys(shape);\n    const symbolKeys = Object.getOwnPropertySymbols(shape);\n    // a symbol has no source literal, so it is hoisted as a constant; `keys` stays string-only where the emitted code uses `for...in`\n    const allKeys = symbolKeys.length ? [...keys, ...symbolKeys] : keys;\n    const keyExpr = (k) => (typeof k === \"symbol\" ? addConstant(ctx, k) : util.esc(k));\n    const propKey = (k) => (typeof k === \"symbol\" ? `[${keyExpr(k)}]` : util.esc(k));\n    const propShape = shape;\n    // `__proto__` as an own shape key can't be expressed in an output object literal (the literal form sets the prototype instead of an own property).\n    if (keys.includes(\"__proto__\")) {\n        throw new ZodCompileUnsupportedError('object shape key \"__proto__\"');\n    }\n    // Map from key to output accessor for that property\n    const propOutputs = new Map();\n    // Validate each property and collect output accessors\n    for (const key of allKeys) {\n        const propSchema = propShape[key];\n        const kx = keyExpr(key);\n        // Always cache the property read: the runtime reads input[key] exactly once, so a getter must not be re-read by checks or output assembly.\n        const inputVar = newVar(ctx);\n        doc.write(`const ${inputVar} = ${accessor}[${kx}];`);\n        if (propSchema._zod.optin !== undefined) {\n            // Any optin rung means the key may be omitted. The runtime runs the property anyway and ignores issues only when the key is genuinely absent, which is what makes exactOptional compositional.\n            const outputVar = newVar(ctx);\n            doc.write(`let ${outputVar} = (() => {`);\n            doc.indented((d) => {\n                const outputAccessor = compileChild(d, ctx, propSchema, inputVar);\n                d.write(`return ${outputAccessor};`);\n            });\n            doc.write(`})();`);\n            if (propSchema._zod.optout === \"optional\") {\n                doc.write(`if (${outputVar} === INVALID) {`);\n                doc.indented((d) => {\n                    d.write(`if (${kx} in ${accessor}) return INVALID;`);\n                    d.write(`${outputVar} = undefined;`);\n                });\n                doc.write(`}`);\n            }\n            else {\n                doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n            }\n            propOutputs.set(key, outputVar);\n        }\n        else {\n            if (requiresPresenceCheck(propSchema)) {\n                doc.write(`if (!(${kx} in ${accessor})) return INVALID;`);\n            }\n            // Generate check and get output accessor\n            const outputAccessor = compileChild(doc, ctx, propSchema, inputVar, buildsValue);\n            if (outputAccessor !== null)\n                propOutputs.set(key, outputAccessor);\n        }\n    }\n    // Handle catchall\n    const catchall = def.catchall;\n    let unknownKeysMode = \"none\";\n    if (catchall) {\n        const catchallType = catchall._zod.def.type;\n        if (catchallType === \"never\") {\n            // Strict: one `for...in`, as the runtime does, so inherited enumerable keys count. An undeclared `__proto__` is reported here and excluded only from the output (#6221); an own-key count would wrongly reject a class instance.\n            const condition = keys.map((k) => `k !== ${util.esc(k)}`).join(\" && \") || \"true\";\n            doc.write(`for (const k in ${accessor}) {`);\n            doc.indented((d) => {\n                d.write(`if (${condition}) return INVALID;`);\n            });\n            doc.write(`}`);\n        }\n        else if ((catchallType === \"unknown\" || catchallType === \"any\") && !catchall._zod.def.checks?.length) {\n            unknownKeysMode = \"passthrough\";\n        }\n        else {\n            unknownKeysMode = \"schema\";\n        }\n    }\n    // else: strip mode (no catchall) - unknown keys ignored, only include known keys\n    // defaulted required outputs keep their keys even when undefined\n    const outputVar = newVar(ctx);\n    const hasConditionalKeys = allKeys.some((k) => mayOmitUndefined(propShape[k]) || dropsWhenAbsent(propShape[k]));\n    // Assert mode: every declared key is validated above, so the output literal and the unknown-key copy are pure waste. A `never` catchall already emitted its rejection loop; a schema catchall still has to validate the values it would otherwise have stored.\n    if (!buildsValue) {\n        if (unknownKeysMode === \"schema\") {\n            const knownSet = keys.length > 0 ? addConstant(ctx, new Set(keys)) : null;\n            doc.write(`for (const k in ${accessor}) {`);\n            doc.indented((d) => {\n                d.write(`if (k === \"__proto__\") continue;`);\n                if (knownSet)\n                    d.write(`if (${knownSet}.has(k)) continue;`);\n                const valVar = newVar(ctx);\n                d.write(`const ${valVar} = ${accessor}[k];`);\n                compileChild(d, ctx, catchall, valVar, false);\n            });\n            doc.write(`}`);\n        }\n        return null;\n    }\n    if (!hasConditionalKeys) {\n        const propLiterals = allKeys.map((k) => `${propKey(k)}: ${propOutputs.get(k)}`).join(\", \");\n        doc.write(`const ${outputVar} = { ${propLiterals} };`);\n    }\n    else {\n        doc.write(`const ${outputVar} = {};`);\n        for (const k of allKeys) {\n            const kx = keyExpr(k);\n            const out = propOutputs.get(k);\n            if (dropsWhenAbsent(propShape[k])) {\n                doc.write(`if (${kx} in ${accessor}) ${outputVar}[${kx}] = ${out};`);\n            }\n            else if (mayOmitUndefined(propShape[k])) {\n                doc.write(`if (${out} !== undefined || ${kx} in ${accessor}) ${outputVar}[${kx}] = ${out};`);\n            }\n            else {\n                doc.write(`${outputVar}[${kx}] = ${out};`);\n            }\n        }\n    }\n    if (unknownKeysMode !== \"none\") {\n        // Unknown keys are written directly into the output after shape keys — for...in (like the runtime) so inherited enumerables participate.\n        const knownSet = keys.length > 0 ? addConstant(ctx, new Set(keys)) : null;\n        doc.write(`for (const k in ${accessor}) {`);\n        doc.indented((d) => {\n            // Skip __proto__: assigning obj[\"__proto__\"] on a plain {} replaces the prototype via the setter rather than adding an own property. Mirrors the runtime catchall fix (#5898).\n            d.write(`if (k === \"__proto__\") continue;`);\n            if (knownSet)\n                d.write(`if (${knownSet}.has(k)) continue;`);\n            if (unknownKeysMode === \"passthrough\") {\n                d.write(`${outputVar}[k] = ${accessor}[k];`);\n            }\n            else {\n                const valVar = newVar(ctx);\n                d.write(`const ${valVar} = ${accessor}[k];`);\n                const catchallOut = compileChild(d, ctx, catchall, valVar);\n                d.write(`${outputVar}[k] = ${catchallOut};`);\n            }\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_905)
                                                            value_906 = _Cell(True)
                                                            _stmt_stack[-1].append(value_906)
                                                            value_907 = _Cell(True)
                                                            _stmt_stack[-1].append(value_907)
                                                            def value_908():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_908()
                                                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_530cf5b44d), (state, ))
                                                            value_909 = _roots.keep(value_908())
                                                            value_910 = _Cell(value_909)
                                                            _stmt_stack[-1].append(value_910)
                                                            value_911 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_902, value_903, value_904, value_905, value_906, value_907, value_910)
                                                            _stmt_stack[-1].append(value_911)
                                                            value_912 = _Cell(value_911)
                                                            _stmt_stack[-1].append(value_912)
                                                            value_913 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_913)
                                                            value_914 = _Cell(value_913)
                                                            _stmt_stack[-1].append(value_914)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_915 = local_t2p_l794_27b0d47a26_3.get()
                                                                    _stmt_stack[-1].append(value_915)
                                                                    value_916 = _Cell(value_915)
                                                                    _stmt_stack[-1].append(value_916)
                                                                    value_917 = local_t2p_l795_04ea3e215e_4.get()
                                                                    _stmt_stack[-1].append(value_917)
                                                                    value_918 = _Cell(value_917)
                                                                    _stmt_stack[-1].append(value_918)
                                                                    value_919 = local_t2p_l796_5bc983b448_5.get()
                                                                    _stmt_stack[-1].append(value_919)
                                                                    value_920 = _Cell(value_919)
                                                                    _stmt_stack[-1].append(value_920)
                                                                    value_921 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    _stmt_stack[-1].append(value_921)
                                                                    value_922 = _Cell(value_921)
                                                                    _stmt_stack[-1].append(value_922)
                                                                    value_923 = local_t2p_l803_d977491218_30.get()
                                                                    _stmt_stack[-1].append(value_923)
                                                                    value_924 = _Cell(value_923)
                                                                    _stmt_stack[-1].append(value_924)
                                                                    value_925 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_924)
                                                                    _stmt_stack[-1].append(value_925)
                                                                    value_926 = _Cell(value_925)
                                                                    _stmt_stack[-1].append(value_926)
                                                                    value_927 = _roots.keep(_Vector([value_916, value_918, value_920, value_922, value_926], 5))
                                                                    local_t2p_l836_70b0063153_927 = _roots.bind(_Cell(value_927))
                                                                value_929 = _roots.keep(local_t2p_l836_70b0063153_927)
                                                                value_930 = value_929
                                                            value_931 = _Cell(value_930)
                                                            _stmt_stack[-1].append(value_931)
                                                            value_932 = _Cell("generateObjectCheck")
                                                            _stmt_stack[-1].append(value_932)
                                                            value_933 = _Cell(True)
                                                            _stmt_stack[-1].append(value_933)
                                                            value_934 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_912, value_914, value_931, value_932, value_933)
                                                            _stmt_stack[-1].append(value_934)
                                                            local_t2p_l837_b176fe1916_934 = value_934
                                                            _roots.scopes[-1].append(local_t2p_l837_b176fe1916_934)
                                                        with _roots.heap.statement_context:
                                                            value_936 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_936)
                                                            value_937 = _Cell(value_936)
                                                            _stmt_stack[-1].append(value_937)
                                                            value_938 = local_t2p_l837_b176fe1916_934
                                                            value_939 = _Cell(value_938)
                                                            _stmt_stack[-1].append(value_939)
                                                            value_940 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_937, value_939)
                                                        value_941 = local_t2p_l837_b176fe1916_934
                                                        value_942 = value_941
                                                    value_943 = _roots.keep(value_942)
                                            _stmt_stack.append([])
                                            try:
                                                value_944 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_944)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_944, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_901()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_945 = local_t2p_l809_89e6ac0d34_143
                                    value_946 = value_945 <= 14
                                    if value_946:
                                        def value_947():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_948 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:50155")
                                                            _stmt_stack[-1].append(value_948)
                                                            value_949 = _Cell("generateOptionalCheck")
                                                            _stmt_stack[-1].append(value_949)
                                                            value_950 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_950)
                                                            value_951 = _Cell("function generateOptionalCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    if (isExactOptional(schema)) {\n        return generateCheck(doc, ctx, def.innerType, accessor, buildsValue);\n    }\n    // Same question $ZodOptional asks: only the top rung of the optin ladder substitutes a value for an absent input, so only it is worth running on `undefined`. Every other rung leaves the value intact, which is the skip branch below.\n    if (def.innerType._zod.optin === \"defaulted\") {\n        const outputVar = newVar(ctx);\n        const branchVar = newVar(ctx);\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} === undefined) {`);\n        doc.indented((d) => {\n            d.write(`const ${branchVar} = (() => {`);\n            d.indented((d2) => {\n                const innerOutput = generateCheck(d2, ctx, def.innerType, accessor);\n                d2.write(`return ${innerOutput};`);\n            });\n            d.write(`})();`);\n            d.write(`if (${branchVar} !== INVALID) ${outputVar} = ${branchVar};`);\n        });\n        doc.write(`} else {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput};`);\n        });\n        doc.write(`}`);\n        return outputVar;\n    }\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    if (outputVar)\n        doc.write(`let ${outputVar};`);\n    doc.write(`if (${accessor} !== undefined) {`);\n    doc.indented((d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_951)
                                                            value_952 = _Cell(True)
                                                            _stmt_stack[-1].append(value_952)
                                                            value_953 = _Cell(True)
                                                            _stmt_stack[-1].append(value_953)
                                                            def value_954():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_954()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6cf347742c), (state, ))
                                                            value_955 = _roots.keep(value_954())
                                                            value_956 = _Cell(value_955)
                                                            _stmt_stack[-1].append(value_956)
                                                            value_957 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_948, value_949, value_950, value_951, value_952, value_953, value_956)
                                                            _stmt_stack[-1].append(value_957)
                                                            value_958 = _Cell(value_957)
                                                            _stmt_stack[-1].append(value_958)
                                                            value_959 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_959)
                                                            value_960 = _Cell(value_959)
                                                            _stmt_stack[-1].append(value_960)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_961 = local_t2p_l794_27b0d47a26_3.get()
                                                                    _stmt_stack[-1].append(value_961)
                                                                    value_962 = _Cell(value_961)
                                                                    _stmt_stack[-1].append(value_962)
                                                                    value_963 = local_t2p_l795_04ea3e215e_4.get()
                                                                    _stmt_stack[-1].append(value_963)
                                                                    value_964 = _Cell(value_963)
                                                                    _stmt_stack[-1].append(value_964)
                                                                    value_965 = local_t2p_l796_5bc983b448_5.get()
                                                                    _stmt_stack[-1].append(value_965)
                                                                    value_966 = _Cell(value_965)
                                                                    _stmt_stack[-1].append(value_966)
                                                                    value_967 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    _stmt_stack[-1].append(value_967)
                                                                    value_968 = _Cell(value_967)
                                                                    _stmt_stack[-1].append(value_968)
                                                                    value_969 = local_t2p_l803_d977491218_30.get()
                                                                    _stmt_stack[-1].append(value_969)
                                                                    value_970 = _Cell(value_969)
                                                                    _stmt_stack[-1].append(value_970)
                                                                    value_971 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_970)
                                                                    _stmt_stack[-1].append(value_971)
                                                                    value_972 = _Cell(value_971)
                                                                    _stmt_stack[-1].append(value_972)
                                                                    value_973 = _roots.keep(_Vector([value_962, value_964, value_966, value_968, value_972], 5))
                                                                    local_t2p_l838_d87e7a1018_973 = _roots.bind(_Cell(value_973))
                                                                value_975 = _roots.keep(local_t2p_l838_d87e7a1018_973)
                                                                value_976 = value_975
                                                            value_977 = _Cell(value_976)
                                                            _stmt_stack[-1].append(value_977)
                                                            value_978 = _Cell("generateOptionalCheck")
                                                            _stmt_stack[-1].append(value_978)
                                                            value_979 = _Cell(True)
                                                            _stmt_stack[-1].append(value_979)
                                                            value_980 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_958, value_960, value_977, value_978, value_979)
                                                            _stmt_stack[-1].append(value_980)
                                                            local_t2p_l839_a396722b54_980 = value_980
                                                            _roots.scopes[-1].append(local_t2p_l839_a396722b54_980)
                                                        with _roots.heap.statement_context:
                                                            value_982 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_982)
                                                            value_983 = _Cell(value_982)
                                                            _stmt_stack[-1].append(value_983)
                                                            value_984 = local_t2p_l839_a396722b54_980
                                                            value_985 = _Cell(value_984)
                                                            _stmt_stack[-1].append(value_985)
                                                            value_986 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_983, value_985)
                                                        value_987 = local_t2p_l839_a396722b54_980
                                                        value_988 = value_987
                                                    value_989 = _roots.keep(value_988)
                                            _stmt_stack.append([])
                                            try:
                                                value_990 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_990)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_990, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_947()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_991 = local_t2p_l809_89e6ac0d34_143
                                    value_992 = value_991 <= 15
                                    if value_992:
                                        def value_993():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_994 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:56540")
                                                            _stmt_stack[-1].append(value_994)
                                                            value_995 = _Cell("generateNullableCheck")
                                                            _stmt_stack[-1].append(value_995)
                                                            value_996 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_996)
                                                            value_997 = _Cell("function generateNullableCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    if (outputVar)\n        doc.write(`let ${outputVar} = null;`);\n    doc.write(`if (${accessor} !== null) {`);\n    doc.indented((d) => {\n        const innerOutput = generateCheck(d, ctx, def.innerType, accessor, buildsValue);\n        if (outputVar && innerOutput !== null)\n            d.write(`${outputVar} = ${innerOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_997)
                                                            value_998 = _Cell(True)
                                                            _stmt_stack[-1].append(value_998)
                                                            value_999 = _Cell(True)
                                                            _stmt_stack[-1].append(value_999)
                                                            def value_1000():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1000()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_3644cba936), (state, ))
                                                            value_1001 = _roots.keep(value_1000())
                                                            value_1002 = _Cell(value_1001)
                                                            _stmt_stack[-1].append(value_1002)
                                                            value_1003 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_994, value_995, value_996, value_997, value_998, value_999, value_1002)
                                                            _stmt_stack[-1].append(value_1003)
                                                            value_1004 = _Cell(value_1003)
                                                            _stmt_stack[-1].append(value_1004)
                                                            value_1005 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1005)
                                                            value_1006 = _Cell(value_1005)
                                                            _stmt_stack[-1].append(value_1006)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1007 = local_t2p_l794_27b0d47a26_3.get()
                                                                    _stmt_stack[-1].append(value_1007)
                                                                    value_1008 = _Cell(value_1007)
                                                                    _stmt_stack[-1].append(value_1008)
                                                                    value_1009 = local_t2p_l795_04ea3e215e_4.get()
                                                                    _stmt_stack[-1].append(value_1009)
                                                                    value_1010 = _Cell(value_1009)
                                                                    _stmt_stack[-1].append(value_1010)
                                                                    value_1011 = local_t2p_l796_5bc983b448_5.get()
                                                                    _stmt_stack[-1].append(value_1011)
                                                                    value_1012 = _Cell(value_1011)
                                                                    _stmt_stack[-1].append(value_1012)
                                                                    value_1013 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    _stmt_stack[-1].append(value_1013)
                                                                    value_1014 = _Cell(value_1013)
                                                                    _stmt_stack[-1].append(value_1014)
                                                                    value_1015 = local_t2p_l803_d977491218_30.get()
                                                                    _stmt_stack[-1].append(value_1015)
                                                                    value_1016 = _Cell(value_1015)
                                                                    _stmt_stack[-1].append(value_1016)
                                                                    value_1017 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1016)
                                                                    _stmt_stack[-1].append(value_1017)
                                                                    value_1018 = _Cell(value_1017)
                                                                    _stmt_stack[-1].append(value_1018)
                                                                    value_1019 = _roots.keep(_Vector([value_1008, value_1010, value_1012, value_1014, value_1018], 5))
                                                                    local_t2p_l840_306f836722_1019 = _roots.bind(_Cell(value_1019))
                                                                value_1021 = _roots.keep(local_t2p_l840_306f836722_1019)
                                                                value_1022 = value_1021
                                                            value_1023 = _Cell(value_1022)
                                                            _stmt_stack[-1].append(value_1023)
                                                            value_1024 = _Cell("generateNullableCheck")
                                                            _stmt_stack[-1].append(value_1024)
                                                            value_1025 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1025)
                                                            value_1026 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1004, value_1006, value_1023, value_1024, value_1025)
                                                            _stmt_stack[-1].append(value_1026)
                                                            local_t2p_l841_64d3f155f0_1026 = value_1026
                                                            _roots.scopes[-1].append(local_t2p_l841_64d3f155f0_1026)
                                                        with _roots.heap.statement_context:
                                                            value_1028 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1028)
                                                            value_1029 = _Cell(value_1028)
                                                            _stmt_stack[-1].append(value_1029)
                                                            value_1030 = local_t2p_l841_64d3f155f0_1026
                                                            value_1031 = _Cell(value_1030)
                                                            _stmt_stack[-1].append(value_1031)
                                                            value_1032 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1029, value_1031)
                                                        value_1033 = local_t2p_l841_64d3f155f0_1026
                                                        value_1034 = value_1033
                                                    value_1035 = _roots.keep(value_1034)
                                            _stmt_stack.append([])
                                            try:
                                                value_1036 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1036)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1036, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_993()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1037 = local_t2p_l809_89e6ac0d34_143
                                    value_1038 = value_1037 <= 16
                                    if value_1038:
                                        def value_1039():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1040 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:57316")
                                                            _stmt_stack[-1].append(value_1040)
                                                            value_1041 = _Cell("generateArrayCheck")
                                                            _stmt_stack[-1].append(value_1041)
                                                            value_1042 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1042)
                                                            value_1043 = _Cell("function generateArrayCheck(doc, ctx, schema, accessor, buildsValue = true) {\n    const def = schema._zod.def;\n    doc.write(`if (!Array.isArray(${accessor})) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.length`);\n    // Build a new array with validated/transformed elements.\n    const outputVar = buildsValue ? newVar(ctx) : null;\n    const iVar = newVar(ctx);\n    const elemVar = newVar(ctx);\n    if (outputVar)\n        doc.write(`const ${outputVar} = new Array(${accessor}.length);`);\n    doc.write(`for (let ${iVar} = 0; ${iVar} < ${accessor}.length; ${iVar}++) {`);\n    doc.indented((d) => {\n        d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n        const elemOutput = compileChild(d, ctx, def.element, elemVar, buildsValue);\n        if (outputVar && elemOutput !== null)\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1043)
                                                            value_1044 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1044)
                                                            value_1045 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1045)
                                                            def value_1046():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1046()
                                                                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_d6288fc631), (state, ))
                                                            value_1047 = _roots.keep(value_1046())
                                                            value_1048 = _Cell(value_1047)
                                                            _stmt_stack[-1].append(value_1048)
                                                            value_1049 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1040, value_1041, value_1042, value_1043, value_1044, value_1045, value_1048)
                                                            _stmt_stack[-1].append(value_1049)
                                                            value_1050 = _Cell(value_1049)
                                                            _stmt_stack[-1].append(value_1050)
                                                            value_1051 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1051)
                                                            value_1052 = _Cell(value_1051)
                                                            _stmt_stack[-1].append(value_1052)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1053 = local_t2p_l794_27b0d47a26_3.get()
                                                                    _stmt_stack[-1].append(value_1053)
                                                                    value_1054 = _Cell(value_1053)
                                                                    _stmt_stack[-1].append(value_1054)
                                                                    value_1055 = local_t2p_l795_04ea3e215e_4.get()
                                                                    _stmt_stack[-1].append(value_1055)
                                                                    value_1056 = _Cell(value_1055)
                                                                    _stmt_stack[-1].append(value_1056)
                                                                    value_1057 = local_t2p_l796_5bc983b448_5.get()
                                                                    _stmt_stack[-1].append(value_1057)
                                                                    value_1058 = _Cell(value_1057)
                                                                    _stmt_stack[-1].append(value_1058)
                                                                    value_1059 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    _stmt_stack[-1].append(value_1059)
                                                                    value_1060 = _Cell(value_1059)
                                                                    _stmt_stack[-1].append(value_1060)
                                                                    value_1061 = local_t2p_l803_d977491218_30.get()
                                                                    _stmt_stack[-1].append(value_1061)
                                                                    value_1062 = _Cell(value_1061)
                                                                    _stmt_stack[-1].append(value_1062)
                                                                    value_1063 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1062)
                                                                    _stmt_stack[-1].append(value_1063)
                                                                    value_1064 = _Cell(value_1063)
                                                                    _stmt_stack[-1].append(value_1064)
                                                                    value_1065 = _roots.keep(_Vector([value_1054, value_1056, value_1058, value_1060, value_1064], 5))
                                                                    local_t2p_l842_6642327029_1065 = _roots.bind(_Cell(value_1065))
                                                                value_1067 = _roots.keep(local_t2p_l842_6642327029_1065)
                                                                value_1068 = value_1067
                                                            value_1069 = _Cell(value_1068)
                                                            _stmt_stack[-1].append(value_1069)
                                                            value_1070 = _Cell("generateArrayCheck")
                                                            _stmt_stack[-1].append(value_1070)
                                                            value_1071 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1071)
                                                            value_1072 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1050, value_1052, value_1069, value_1070, value_1071)
                                                            _stmt_stack[-1].append(value_1072)
                                                            local_t2p_l843_fa5e63dcb0_1072 = value_1072
                                                            _roots.scopes[-1].append(local_t2p_l843_fa5e63dcb0_1072)
                                                        with _roots.heap.statement_context:
                                                            value_1074 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1074)
                                                            value_1075 = _Cell(value_1074)
                                                            _stmt_stack[-1].append(value_1075)
                                                            value_1076 = local_t2p_l843_fa5e63dcb0_1072
                                                            value_1077 = _Cell(value_1076)
                                                            _stmt_stack[-1].append(value_1077)
                                                            value_1078 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1075, value_1077)
                                                        value_1079 = local_t2p_l843_fa5e63dcb0_1072
                                                        value_1080 = value_1079
                                                    value_1081 = _roots.keep(value_1080)
                                            _stmt_stack.append([])
                                            try:
                                                value_1082 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1082)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1082, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1039()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1083 = local_t2p_l809_89e6ac0d34_143
                                    value_1084 = value_1083 <= 17
                                    if value_1084:
                                        def value_1085():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1086 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:58240")
                                                            _stmt_stack[-1].append(value_1086)
                                                            value_1087 = _Cell("generateLiteralCheck")
                                                            _stmt_stack[-1].append(value_1087)
                                                            value_1088 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1088)
                                                            value_1089 = _Cell("function generateLiteralCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const values = def.values;\n    // Anything but a single value goes through Set.has: multi-value so every value participates, empty so nothing does — values[0] would be undefined and compile to an `!== undefined` check that accepts it. Single-value stays inlined for speed.\n    if (values.length !== 1) {\n        const literalSet = addConstant(ctx, new Set(values));\n        doc.write(`if (!${literalSet}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    const value = values[0];\n    // `$ZodLiteral` matches with `values.has`, i.e. SameValueZero, so NaN matches itself. `x !== NaN` is true for every input, which would reject everything — hand it to the same Set form the multi-value path uses.\n    if (typeof value === \"number\" && Number.isNaN(value)) {\n        const literalSet = addConstant(ctx, new Set(values));\n        doc.write(`if (!${literalSet}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    if (typeof value === \"string\") {\n        doc.write(`if (${accessor} !== ${util.esc(value)}) return INVALID;`);\n    }\n    else if (typeof value === \"number\" || typeof value === \"boolean\") {\n        doc.write(`if (${accessor} !== ${value}) return INVALID;`);\n    }\n    else if (value === null) {\n        doc.write(`if (${accessor} !== null) return INVALID;`);\n    }\n    else if (value === undefined) {\n        doc.write(`if (${accessor} !== undefined) return INVALID;`);\n    }\n    else if (typeof value === \"bigint\") {\n        doc.write(`if (${accessor} !== ${value}n) return INVALID;`);\n    }\n    else {\n        throw new ZodCompileUnsupportedError(`literal type ${typeof value}`);\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1089)
                                                            value_1090 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1090)
                                                            value_1091 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1091)
                                                            def value_1092():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1092()
                                                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_8b88ef91ec), (state, ))
                                                            value_1093 = _roots.keep(value_1092())
                                                            value_1094 = _Cell(value_1093)
                                                            _stmt_stack[-1].append(value_1094)
                                                            value_1095 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1086, value_1087, value_1088, value_1089, value_1090, value_1091, value_1094)
                                                            _stmt_stack[-1].append(value_1095)
                                                            value_1096 = _Cell(value_1095)
                                                            _stmt_stack[-1].append(value_1096)
                                                            value_1097 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1097)
                                                            value_1098 = _Cell(value_1097)
                                                            _stmt_stack[-1].append(value_1098)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1099 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1100 = _Cell(value_1099)
                                                                    value_1101 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1102 = _Cell(value_1101)
                                                                    value_1103 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1104 = _Cell(value_1103)
                                                                    value_1105 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1106 = _Cell(value_1105)
                                                                    value_1107 = _Vector([value_1100, value_1102, value_1104, value_1106], 4)
                                                                    local_t2p_l844_629c53ca5e_1107 = _roots.bind(_Cell(value_1107))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1109 = _roots.keep(local_t2p_l844_629c53ca5e_1107)
                                                                value_1110 = value_1109
                                                            value_1111 = _Cell(value_1110)
                                                            _stmt_stack[-1].append(value_1111)
                                                            value_1112 = _Cell("generateLiteralCheck")
                                                            _stmt_stack[-1].append(value_1112)
                                                            value_1113 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1113)
                                                            value_1114 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1096, value_1098, value_1111, value_1112, value_1113)
                                                            _stmt_stack[-1].append(value_1114)
                                                            local_t2p_l845_203952d32f_1114 = value_1114
                                                            _roots.scopes[-1].append(local_t2p_l845_203952d32f_1114)
                                                        with _roots.heap.statement_context:
                                                            value_1116 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1116)
                                                            value_1117 = _Cell(value_1116)
                                                            _stmt_stack[-1].append(value_1117)
                                                            value_1118 = local_t2p_l845_203952d32f_1114
                                                            value_1119 = _Cell(value_1118)
                                                            _stmt_stack[-1].append(value_1119)
                                                            value_1120 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1117, value_1119)
                                                        value_1121 = local_t2p_l845_203952d32f_1114
                                                        value_1122 = value_1121
                                                    value_1123 = _roots.keep(value_1122)
                                            _stmt_stack.append([])
                                            try:
                                                value_1124 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1124)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1124, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1085()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1125 = local_t2p_l809_89e6ac0d34_143
                                    value_1126 = value_1125 <= 18
                                    if value_1126:
                                        def value_1127():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1128 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60000")
                                                            _stmt_stack[-1].append(value_1128)
                                                            value_1129 = _Cell("generateEnumCheck")
                                                            _stmt_stack[-1].append(value_1129)
                                                            value_1130 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1130)
                                                            value_1131 = _Cell("function generateEnumCheck(doc, ctx, schema, accessor) {\n    const values = schema._zod.values;\n    // z.partialRecord and friends clear `_zod.values`, leaving no set to test membership against. Throw rather than emit INVALID so a union falls back whole instead of counting a false rejection.\n    if (!values) {\n        throw new ZodCompileUnsupportedError(\"enum schema without enumerated values\");\n    }\n    const enumSet = addConstant(ctx, values);\n    doc.write(`if (!${enumSet}.has(${accessor})) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1131)
                                                            value_1132 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1132)
                                                            value_1133 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1133)
                                                            def value_1134():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1134()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_6ca50e0cdb), (state, ))
                                                            value_1135 = _roots.keep(value_1134())
                                                            value_1136 = _Cell(value_1135)
                                                            _stmt_stack[-1].append(value_1136)
                                                            value_1137 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1128, value_1129, value_1130, value_1131, value_1132, value_1133, value_1136)
                                                            _stmt_stack[-1].append(value_1137)
                                                            value_1138 = _Cell(value_1137)
                                                            _stmt_stack[-1].append(value_1138)
                                                            value_1139 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1139)
                                                            value_1140 = _Cell(value_1139)
                                                            _stmt_stack[-1].append(value_1140)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1141 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1142 = _Cell(value_1141)
                                                                    value_1143 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1144 = _Cell(value_1143)
                                                                    value_1145 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1146 = _Cell(value_1145)
                                                                    value_1147 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1148 = _Cell(value_1147)
                                                                    value_1149 = _Vector([value_1142, value_1144, value_1146, value_1148], 4)
                                                                    local_t2p_l846_4f06959680_1149 = _roots.bind(_Cell(value_1149))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1151 = _roots.keep(local_t2p_l846_4f06959680_1149)
                                                                value_1152 = value_1151
                                                            value_1153 = _Cell(value_1152)
                                                            _stmt_stack[-1].append(value_1153)
                                                            value_1154 = _Cell("generateEnumCheck")
                                                            _stmt_stack[-1].append(value_1154)
                                                            value_1155 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1155)
                                                            value_1156 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1138, value_1140, value_1153, value_1154, value_1155)
                                                            _stmt_stack[-1].append(value_1156)
                                                            local_t2p_l847_6e7a22aa7c_1156 = value_1156
                                                            _roots.scopes[-1].append(local_t2p_l847_6e7a22aa7c_1156)
                                                        with _roots.heap.statement_context:
                                                            value_1158 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1158)
                                                            value_1159 = _Cell(value_1158)
                                                            _stmt_stack[-1].append(value_1159)
                                                            value_1160 = local_t2p_l847_6e7a22aa7c_1156
                                                            value_1161 = _Cell(value_1160)
                                                            _stmt_stack[-1].append(value_1161)
                                                            value_1162 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1159, value_1161)
                                                        value_1163 = local_t2p_l847_6e7a22aa7c_1156
                                                        value_1164 = value_1163
                                                    value_1165 = _roots.keep(value_1164)
                                            _stmt_stack.append([])
                                            try:
                                                value_1166 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1166)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1166, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1127()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1167 = local_t2p_l809_89e6ac0d34_143
                                    value_1168 = value_1167 <= 19
                                    if value_1168:
                                        def value_1169():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_1170 = _Cell("innerOut")
                                                        _stmt_stack[-1].append(value_1170)
                                                        value_1171 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1171)
                                                        value_1172 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1170, value_1171)
                                                        _stmt_stack[-1].append(value_1172)
                                                        local_t2p_l848_a567c30fd7_1172 = value_1172
                                                        _roots.scopes[-1].append(local_t2p_l848_a567c30fd7_1172)
                                                    with _roots.heap.statement_context:
                                                        value_1174 = _Cell("frozenVar")
                                                        _stmt_stack[-1].append(value_1174)
                                                        value_1175 = _Cell(False)
                                                        _stmt_stack[-1].append(value_1175)
                                                        value_1176 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_1174, value_1175)
                                                        _stmt_stack[-1].append(value_1176)
                                                        local_t2p_l849_f06c4e3c00_1176 = value_1176
                                                        _roots.scopes[-1].append(local_t2p_l849_f06c4e3c00_1176)
                                                    with _roots.heap.statement_context:
                                                        value_1178 = local_t2p_l848_a567c30fd7_1172
                                                        value_1179 = _Cell(value_1178)
                                                        _stmt_stack[-1].append(value_1179)
                                                        value_1180 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60542")
                                                        _stmt_stack[-1].append(value_1180)
                                                        value_1181 = _Cell("generateWrapperCheck")
                                                        _stmt_stack[-1].append(value_1181)
                                                        value_1182 = _Cell(4.0)
                                                        _stmt_stack[-1].append(value_1182)
                                                        value_1183 = _Cell("function generateWrapperCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    return generateCheck(doc, ctx, def.innerType, accessor);\n}")
                                                        _stmt_stack[-1].append(value_1183)
                                                        value_1184 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1184)
                                                        value_1185 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1185)
                                                        def value_1186():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_1186()
                                                            return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600), (state, ))
                                                        value_1187 = _roots.keep(value_1186())
                                                        value_1188 = _Cell(value_1187)
                                                        _stmt_stack[-1].append(value_1188)
                                                        value_1189 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1180, value_1181, value_1182, value_1183, value_1184, value_1185, value_1188)
                                                        _stmt_stack[-1].append(value_1189)
                                                        value_1190 = _Cell(value_1189)
                                                        _stmt_stack[-1].append(value_1190)
                                                        value_1191 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1191)
                                                        value_1192 = _Cell(value_1191)
                                                        _stmt_stack[-1].append(value_1192)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1193 = local_t2p_l794_27b0d47a26_3.get()
                                                                value_1194 = _Cell(value_1193)
                                                                value_1195 = local_t2p_l795_04ea3e215e_4.get()
                                                                value_1196 = _Cell(value_1195)
                                                                value_1197 = local_t2p_l796_5bc983b448_5.get()
                                                                value_1198 = _Cell(value_1197)
                                                                value_1199 = local_t2p_l797_4bfa0013d6_6.get()
                                                                value_1200 = _Cell(value_1199)
                                                                value_1201 = _Vector([value_1194, value_1196, value_1198, value_1200], 4)
                                                                local_t2p_l850_0b696ecda2_1201 = _roots.bind(_Cell(value_1201))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1203 = _roots.keep(local_t2p_l850_0b696ecda2_1201)
                                                            value_1204 = value_1203
                                                        value_1205 = _Cell(value_1204)
                                                        _stmt_stack[-1].append(value_1205)
                                                        value_1206 = _Cell("generateWrapperCheck")
                                                        _stmt_stack[-1].append(value_1206)
                                                        value_1207 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1207)
                                                        value_1208 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1190, value_1192, value_1205, value_1206, value_1207)
                                                        _stmt_stack[-1].append(value_1208)
                                                        value_1209 = _Cell(value_1208)
                                                        _stmt_stack[-1].append(value_1209)
                                                        value_1210 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1179, value_1209)
                                                    with _roots.heap.statement_context:
                                                        value_1211 = local_t2p_l849_f06c4e3c00_1176
                                                        value_1212 = _Cell(value_1211)
                                                        _stmt_stack[-1].append(value_1212)
                                                        value_1213 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:10852")
                                                        _stmt_stack[-1].append(value_1213)
                                                        value_1214 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_1214)
                                                        value_1215 = _Cell(1.0)
                                                        _stmt_stack[-1].append(value_1215)
                                                        value_1216 = _Cell("function newVar(ctx) {\n    return `v${ctx.varCounter++}`;\n}")
                                                        _stmt_stack[-1].append(value_1216)
                                                        value_1217 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1217)
                                                        value_1218 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1218)
                                                        def value_1219():
                                                            def invoke(argument0, argument1, argument2, argument3):
                                                                return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                            def clone():
                                                                return value_1219()
                                                            return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_38873a49c2), (state, ))
                                                        value_1220 = _roots.keep(value_1219())
                                                        value_1221 = _Cell(value_1220)
                                                        _stmt_stack[-1].append(value_1221)
                                                        value_1222 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1213, value_1214, value_1215, value_1216, value_1217, value_1218, value_1221)
                                                        _stmt_stack[-1].append(value_1222)
                                                        value_1223 = _Cell(value_1222)
                                                        _stmt_stack[-1].append(value_1223)
                                                        value_1224 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1224)
                                                        value_1225 = _Cell(value_1224)
                                                        _stmt_stack[-1].append(value_1225)
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1226 = local_t2p_l795_04ea3e215e_4.get()
                                                                value_1227 = _Cell(value_1226)
                                                                value_1228 = _Vector([value_1227], 1)
                                                                local_t2p_l851_e0ba5d4a20_1228 = _roots.bind(_Cell(value_1228))
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            value_1230 = _roots.keep(local_t2p_l851_e0ba5d4a20_1228)
                                                            value_1231 = value_1230
                                                        value_1232 = _Cell(value_1231)
                                                        _stmt_stack[-1].append(value_1232)
                                                        value_1233 = _Cell("newVar")
                                                        _stmt_stack[-1].append(value_1233)
                                                        value_1234 = _Cell(True)
                                                        _stmt_stack[-1].append(value_1234)
                                                        value_1235 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1223, value_1225, value_1232, value_1233, value_1234)
                                                        _stmt_stack[-1].append(value_1235)
                                                        value_1236 = _Cell(value_1235)
                                                        _stmt_stack[-1].append(value_1236)
                                                        value_1237 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_1212, value_1236)
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            try:
                                                                value_1238 = local_t2p_l794_27b0d47a26_3.get()
                                                                local_t2p_l852_424eb2d74c_1238 = value_1238
                                                                _roots.scopes[-1].append(local_t2p_l852_424eb2d74c_1238)
                                                            finally:
                                                                if _stmt_heap.tables:
                                                                    _stmt_heap.work += 1
                                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                        _stmt_heap.collect()
                                                            with _roots.heap.statement_context:
                                                                value_1240 = local_t2p_l852_424eb2d74c_1238
                                                                value_1241 = _Cell(value_1240)
                                                                _stmt_stack[-1].append(value_1241)
                                                                value_1242 = "write"
                                                                value_1243 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1242,))
                                                                _stmt_stack[-1].append(value_1243)
                                                                value_1244 = _Cell(value_1243)
                                                                _stmt_stack[-1].append(value_1244)
                                                                value_1245 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_1241, value_1244)
                                                                _stmt_stack[-1].append(value_1245)
                                                                local_t2p_l853_a16b08583d_1245 = value_1245
                                                                _roots.scopes[-1].append(local_t2p_l853_a16b08583d_1245)
                                                            with _roots.heap.statement_context:
                                                                value_1247 = local_t2p_l852_424eb2d74c_1238
                                                                value_1248 = _Cell(value_1247)
                                                                _stmt_stack[-1].append(value_1248)
                                                                value_1249 = local_t2p_l853_a16b08583d_1245
                                                                value_1250 = _Cell(value_1249)
                                                                _stmt_stack[-1].append(value_1250)
                                                                value_1251 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_1248, value_1250)
                                                                _stmt_stack[-1].append(value_1251)
                                                                local_t2p_l854_15d1a88b43_1251 = value_1251
                                                                _roots.scopes[-1].append(local_t2p_l854_15d1a88b43_1251)
                                                            value_1253 = local_t2p_l854_15d1a88b43_1251
                                                            value_1254 = _Cell(value_1253)
                                                            _stmt_stack[-1].append(value_1254)
                                                            value_1255 = local_t2p_l852_424eb2d74c_1238
                                                            value_1256 = _Cell(value_1255)
                                                            _stmt_stack[-1].append(value_1256)
                                                            value_1257 = local_t2p_l853_a16b08583d_1245
                                                            value_1258 = _Cell(value_1257)
                                                            _stmt_stack[-1].append(value_1258)
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1259 = "const "
                                                                    value_1260 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1259,))
                                                                    _stmt_stack[-1].append(value_1260)
                                                                    value_1261 = _Cell(value_1260)
                                                                    _stmt_stack[-1].append(value_1261)
                                                                    value_1262 = local_t2p_l849_f06c4e3c00_1176
                                                                    value_1263 = _Cell(value_1262)
                                                                    _stmt_stack[-1].append(value_1263)
                                                                    value_1264 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1263)
                                                                    _stmt_stack[-1].append(value_1264)
                                                                    value_1265 = _Cell(value_1264)
                                                                    _stmt_stack[-1].append(value_1265)
                                                                    value_1266 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1265)
                                                                    _stmt_stack[-1].append(value_1266)
                                                                    value_1267 = _Cell(value_1266)
                                                                    _stmt_stack[-1].append(value_1267)
                                                                    value_1268 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1261, value_1267)
                                                                    _stmt_stack[-1].append(value_1268)
                                                                    value_1269 = _Cell(value_1268)
                                                                    _stmt_stack[-1].append(value_1269)
                                                                    value_1270 = " = Object.freeze("
                                                                    value_1271 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1270,))
                                                                    _stmt_stack[-1].append(value_1271)
                                                                    value_1272 = _Cell(value_1271)
                                                                    _stmt_stack[-1].append(value_1272)
                                                                    value_1273 = local_t2p_l848_a567c30fd7_1172
                                                                    value_1274 = _Cell(value_1273)
                                                                    _stmt_stack[-1].append(value_1274)
                                                                    value_1275 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1274)
                                                                    _stmt_stack[-1].append(value_1275)
                                                                    value_1276 = _Cell(value_1275)
                                                                    _stmt_stack[-1].append(value_1276)
                                                                    value_1277 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1276)
                                                                    _stmt_stack[-1].append(value_1277)
                                                                    value_1278 = _Cell(value_1277)
                                                                    _stmt_stack[-1].append(value_1278)
                                                                    value_1279 = ");"
                                                                    value_1280 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1279,))
                                                                    _stmt_stack[-1].append(value_1280)
                                                                    value_1281 = _Cell(value_1280)
                                                                    _stmt_stack[-1].append(value_1281)
                                                                    value_1282 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1278, value_1281)
                                                                    _stmt_stack[-1].append(value_1282)
                                                                    value_1283 = _Cell(value_1282)
                                                                    _stmt_stack[-1].append(value_1283)
                                                                    value_1284 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1272, value_1283)
                                                                    _stmt_stack[-1].append(value_1284)
                                                                    value_1285 = _Cell(value_1284)
                                                                    _stmt_stack[-1].append(value_1285)
                                                                    value_1286 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1269, value_1285)
                                                                    _stmt_stack[-1].append(value_1286)
                                                                    value_1287 = _Cell(value_1286)
                                                                    _stmt_stack[-1].append(value_1287)
                                                                    value_1288 = _roots.keep(_Vector([value_1287], 1))
                                                                    local_t2p_l855_9448e4b991_1288 = _roots.bind(_Cell(value_1288))
                                                                value_1290 = _roots.keep(local_t2p_l855_9448e4b991_1288)
                                                                value_1291 = value_1290
                                                            value_1292 = _Cell(value_1291)
                                                            _stmt_stack[-1].append(value_1292)
                                                            value_1293 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_1254, value_1256, value_1258, value_1292)
                                                            _stmt_stack[-1].append(value_1293)
                                                            value_1294 = value_1293
                                                    with _roots.heap.statement_context:
                                                        with _roots.heap.scope_context:
                                                            with _roots.heap.scope_context:
                                                                with _roots.heap.statement_context:
                                                                    value_1295 = local_t2p_l849_f06c4e3c00_1176
                                                                    value_1296 = _Cell(value_1295)
                                                                    _stmt_stack[-1].append(value_1296)
                                                                    value_1297 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1296)
                                                                    _stmt_stack[-1].append(value_1297)
                                                                    local_t2p_l856_5b0935ece8_1297 = value_1297
                                                                    _roots.scopes[-1].append(local_t2p_l856_5b0935ece8_1297)
                                                                with _roots.heap.statement_context:
                                                                    value_1299 = local_t2p_l804_35ac0914a3_34.get()
                                                                    _stmt_stack[-1].append(value_1299)
                                                                    value_1300 = _Cell(value_1299)
                                                                    _stmt_stack[-1].append(value_1300)
                                                                    value_1301 = local_t2p_l856_5b0935ece8_1297
                                                                    value_1302 = _Cell(value_1301)
                                                                    _stmt_stack[-1].append(value_1302)
                                                                    value_1303 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1300, value_1302)
                                                                value_1304 = local_t2p_l856_5b0935ece8_1297
                                                                value_1305 = value_1304
                                                            value_1306 = _roots.keep(value_1305)
                                                    with _roots.heap.statement_context:
                                                        value_1307 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                        _stmt_stack[-1].append(value_1307)
                                                        raise _Thrown("_exception_c4b5d64af4dd8d", value_1307, True)
                                        value_1169()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1308 = local_t2p_l809_89e6ac0d34_143
                                    value_1309 = value_1308 <= 20
                                    if value_1309:
                                        def value_1310():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                value_1311 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60542")
                                                _stmt_stack[-1].append(value_1311)
                                                value_1312 = _Cell("generateWrapperCheck")
                                                _stmt_stack[-1].append(value_1312)
                                                value_1313 = _Cell(4.0)
                                                _stmt_stack[-1].append(value_1313)
                                                value_1314 = _Cell("function generateWrapperCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    return generateCheck(doc, ctx, def.innerType, accessor);\n}")
                                                _stmt_stack[-1].append(value_1314)
                                                value_1315 = _Cell(True)
                                                _stmt_stack[-1].append(value_1315)
                                                value_1316 = _Cell(True)
                                                _stmt_stack[-1].append(value_1316)
                                                def value_1317():
                                                    def invoke(argument0, argument1, argument2, argument3):
                                                        return fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                    def clone():
                                                        return value_1317()
                                                    return _Function(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600), (state, ))
                                                value_1318 = _roots.keep(value_1317())
                                                value_1319 = _Cell(value_1318)
                                                _stmt_stack[-1].append(value_1319)
                                                value_1320 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1311, value_1312, value_1313, value_1314, value_1315, value_1316, value_1319)
                                                _stmt_stack[-1].append(value_1320)
                                                value_1321 = _Cell(value_1320)
                                                _stmt_stack[-1].append(value_1321)
                                                value_1322 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                _stmt_stack[-1].append(value_1322)
                                                value_1323 = _Cell(value_1322)
                                                _stmt_stack[-1].append(value_1323)
                                                with _roots.heap.scope_context:
                                                    try:
                                                        value_1324 = local_t2p_l794_27b0d47a26_3.get()
                                                        value_1325 = _Cell(value_1324)
                                                        value_1326 = local_t2p_l795_04ea3e215e_4.get()
                                                        value_1327 = _Cell(value_1326)
                                                        value_1328 = local_t2p_l796_5bc983b448_5.get()
                                                        value_1329 = _Cell(value_1328)
                                                        value_1330 = local_t2p_l797_4bfa0013d6_6.get()
                                                        value_1331 = _Cell(value_1330)
                                                        value_1332 = _Vector([value_1325, value_1327, value_1329, value_1331], 4)
                                                        local_t2p_l857_d26d744a14_1332 = _roots.bind(_Cell(value_1332))
                                                    finally:
                                                        if _stmt_heap.tables:
                                                            _stmt_heap.work += 1
                                                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                _stmt_heap.collect()
                                                    value_1334 = _roots.keep(local_t2p_l857_d26d744a14_1332)
                                                    value_1335 = value_1334
                                                value_1336 = _Cell(value_1335)
                                                _stmt_stack[-1].append(value_1336)
                                                value_1337 = _Cell("generateWrapperCheck")
                                                _stmt_stack[-1].append(value_1337)
                                                value_1338 = _Cell(True)
                                                _stmt_stack[-1].append(value_1338)
                                                value_1339 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1321, value_1323, value_1336, value_1337, value_1338)
                                                _stmt_stack[-1].append(value_1339)
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        try:
                                                            value_1340 = "true"
                                                            value_1341 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1340,))
                                                            local_t2p_l858_b94bc366e1_1341 = value_1341
                                                            _roots.scopes[-1].append(local_t2p_l858_b94bc366e1_1341)
                                                        finally:
                                                            if _stmt_heap.tables:
                                                                _stmt_heap.work += 1
                                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                    _stmt_heap.collect()
                                                        with _roots.heap.statement_context:
                                                            value_1343 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1343)
                                                            value_1344 = _Cell(value_1343)
                                                            _stmt_stack[-1].append(value_1344)
                                                            value_1345 = local_t2p_l858_b94bc366e1_1341
                                                            value_1346 = _Cell(value_1345)
                                                            _stmt_stack[-1].append(value_1346)
                                                            value_1347 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1344, value_1346)
                                                        value_1348 = local_t2p_l858_b94bc366e1_1341
                                                        value_1349 = value_1348
                                                    value_1350 = _roots.keep(value_1349)
                                            _stmt_stack.append([])
                                            try:
                                                value_1351 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1351)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1351, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1310()
                                    else:
                                        pass
                                _stmt_stack.append([])
                                try:
                                    value_1352 = local_t2p_l809_89e6ac0d34_143
                                    value_1353 = value_1352 <= 21
                                    if value_1353:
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
                                    value_1354 = local_t2p_l809_89e6ac0d34_143
                                    value_1355 = value_1354 <= 22
                                    if value_1355:
                                        def value_1356():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1357 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:60698")
                                                            _stmt_stack[-1].append(value_1357)
                                                            value_1358 = _Cell("generateDefaultCheck")
                                                            _stmt_stack[-1].append(value_1358)
                                                            value_1359 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1359)
                                                            value_1360 = _Cell("function generateDefaultCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // `defaultValue` is an accessor on schemas built through the classic/mini\n    // factories and a plain data property on ones rebuilt programmatically\n    // (deepPartial and friends). Read it off the def either way — taking only\n    // `descriptor.get` silently dropped the default for the second kind, so\n    // `.default(v)` compiled to `undefined` instead of `v`.\n    const descriptor = Object.getOwnPropertyDescriptor(schema._zod.def, \"defaultValue\");\n    const defaultGetter = descriptor\n        ? () => schema._zod.def.defaultValue\n        : undefined;\n    // prefault differs from default: undefined-input is first replaced with the prefault value, then run through the inner schema.\n    if (schema._zod.def.type === \"prefault\") {\n        if (!defaultGetter) {\n            return generateCheck(doc, ctx, def.innerType, accessor);\n        }\n        const defaultFn = addConstant(ctx, defaultGetter);\n        const inputVar = newVar(ctx);\n        doc.write(`let ${inputVar} = ${accessor};`);\n        doc.write(`if (${accessor} === undefined) ${inputVar} = ${defaultFn}();`);\n        return generateCheck(doc, ctx, def.innerType, inputVar);\n    }\n    const outputVar = newVar(ctx);\n    // Default allows undefined (replaces with default value), otherwise validates inner type\n    if (defaultGetter) {\n        const defaultFn = addConstant(ctx, defaultGetter);\n        const cloneFn = addConstant(ctx, util.shallowClone);\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} === undefined) {`);\n        doc.indented((d) => {\n            // Shallow-clone the default so callers can mutate the result without affecting subsequent parses (#5855 — also covers Map/Set).\n            d.write(`${outputVar} = ${cloneFn}(${defaultFn}());`);\n        });\n        doc.write(`} else {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput} === undefined ? ${cloneFn}(${defaultFn}()) : ${innerOutput};`);\n        });\n        doc.write(`}`);\n    }\n    else {\n        doc.write(`let ${outputVar};`);\n        doc.write(`if (${accessor} !== undefined) {`);\n        doc.indented((d) => {\n            const innerOutput = generateCheck(d, ctx, def.innerType, accessor);\n            d.write(`${outputVar} = ${innerOutput};`);\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1360)
                                                            value_1361 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1361)
                                                            value_1362 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1362)
                                                            def value_1363():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1363()
                                                                return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_bd16192313), (state, ))
                                                            value_1364 = _roots.keep(value_1363())
                                                            value_1365 = _Cell(value_1364)
                                                            _stmt_stack[-1].append(value_1365)
                                                            value_1366 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1357, value_1358, value_1359, value_1360, value_1361, value_1362, value_1365)
                                                            _stmt_stack[-1].append(value_1366)
                                                            value_1367 = _Cell(value_1366)
                                                            _stmt_stack[-1].append(value_1367)
                                                            value_1368 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1368)
                                                            value_1369 = _Cell(value_1368)
                                                            _stmt_stack[-1].append(value_1369)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1370 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1371 = _Cell(value_1370)
                                                                    value_1372 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1373 = _Cell(value_1372)
                                                                    value_1374 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1375 = _Cell(value_1374)
                                                                    value_1376 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1377 = _Cell(value_1376)
                                                                    value_1378 = _Vector([value_1371, value_1373, value_1375, value_1377], 4)
                                                                    local_t2p_l859_766004e18a_1378 = _roots.bind(_Cell(value_1378))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1380 = _roots.keep(local_t2p_l859_766004e18a_1378)
                                                                value_1381 = value_1380
                                                            value_1382 = _Cell(value_1381)
                                                            _stmt_stack[-1].append(value_1382)
                                                            value_1383 = _Cell("generateDefaultCheck")
                                                            _stmt_stack[-1].append(value_1383)
                                                            value_1384 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1384)
                                                            value_1385 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1367, value_1369, value_1382, value_1383, value_1384)
                                                            _stmt_stack[-1].append(value_1385)
                                                            local_t2p_l860_be2c5d7a16_1385 = value_1385
                                                            _roots.scopes[-1].append(local_t2p_l860_be2c5d7a16_1385)
                                                        with _roots.heap.statement_context:
                                                            value_1387 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1387)
                                                            value_1388 = _Cell(value_1387)
                                                            _stmt_stack[-1].append(value_1388)
                                                            value_1389 = local_t2p_l860_be2c5d7a16_1385
                                                            value_1390 = _Cell(value_1389)
                                                            _stmt_stack[-1].append(value_1390)
                                                            value_1391 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1388, value_1390)
                                                        value_1392 = local_t2p_l860_be2c5d7a16_1385
                                                        value_1393 = value_1392
                                                    value_1394 = _roots.keep(value_1393)
                                            _stmt_stack.append([])
                                            try:
                                                value_1395 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1395)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1395, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1356()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1396 = local_t2p_l809_89e6ac0d34_143
                                    value_1397 = value_1396 <= 23
                                    if value_1397:
                                        def value_1398():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1399 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:63205")
                                                            _stmt_stack[-1].append(value_1399)
                                                            value_1400 = _Cell("generateNonOptionalCheck")
                                                            _stmt_stack[-1].append(value_1400)
                                                            value_1401 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1401)
                                                            value_1402 = _Cell("function generateNonOptionalCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // The runtime inspects what the inner produced, not what it was given: a catch can turn a defined input into undefined, a default an absent one into a value.\n    const innerOutput = generateCheck(doc, ctx, def.innerType, accessor);\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = ${innerOutput};`);\n    doc.write(`if (${outputVar} === undefined) return INVALID;`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1402)
                                                            value_1403 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1403)
                                                            value_1404 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1404)
                                                            def value_1405():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1405()
                                                                return _Function(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03, invoke, clone, state._function_code(unit_f8e191a28db2.fn____npm_cache_packages_e149b34141797f1bdf_aadba17e03), (state, ))
                                                            value_1406 = _roots.keep(value_1405())
                                                            value_1407 = _Cell(value_1406)
                                                            _stmt_stack[-1].append(value_1407)
                                                            value_1408 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1399, value_1400, value_1401, value_1402, value_1403, value_1404, value_1407)
                                                            _stmt_stack[-1].append(value_1408)
                                                            value_1409 = _Cell(value_1408)
                                                            _stmt_stack[-1].append(value_1409)
                                                            value_1410 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1410)
                                                            value_1411 = _Cell(value_1410)
                                                            _stmt_stack[-1].append(value_1411)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1412 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1413 = _Cell(value_1412)
                                                                    value_1414 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1415 = _Cell(value_1414)
                                                                    value_1416 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1417 = _Cell(value_1416)
                                                                    value_1418 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1419 = _Cell(value_1418)
                                                                    value_1420 = _Vector([value_1413, value_1415, value_1417, value_1419], 4)
                                                                    local_t2p_l861_4b34706d3a_1420 = _roots.bind(_Cell(value_1420))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1422 = _roots.keep(local_t2p_l861_4b34706d3a_1420)
                                                                value_1423 = value_1422
                                                            value_1424 = _Cell(value_1423)
                                                            _stmt_stack[-1].append(value_1424)
                                                            value_1425 = _Cell("generateNonOptionalCheck")
                                                            _stmt_stack[-1].append(value_1425)
                                                            value_1426 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1426)
                                                            value_1427 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1409, value_1411, value_1424, value_1425, value_1426)
                                                            _stmt_stack[-1].append(value_1427)
                                                            local_t2p_l862_a313879781_1427 = value_1427
                                                            _roots.scopes[-1].append(local_t2p_l862_a313879781_1427)
                                                        with _roots.heap.statement_context:
                                                            value_1429 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1429)
                                                            value_1430 = _Cell(value_1429)
                                                            _stmt_stack[-1].append(value_1430)
                                                            value_1431 = local_t2p_l862_a313879781_1427
                                                            value_1432 = _Cell(value_1431)
                                                            _stmt_stack[-1].append(value_1432)
                                                            value_1433 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1430, value_1432)
                                                        value_1434 = local_t2p_l862_a313879781_1427
                                                        value_1435 = value_1434
                                                    value_1436 = _roots.keep(value_1435)
                                            _stmt_stack.append([])
                                            try:
                                                value_1437 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1437)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1437, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1398()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1438 = local_t2p_l809_89e6ac0d34_143
                                    value_1439 = value_1438 <= 24
                                    if value_1439:
                                        def value_1440():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1441 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:63719")
                                                            _stmt_stack[-1].append(value_1441)
                                                            value_1442 = _Cell("generateTupleCheck")
                                                            _stmt_stack[-1].append(value_1442)
                                                            value_1443 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1443)
                                                            value_1444 = _Cell("function generateTupleCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const items = def.items;\n    const rest = def.rest;\n    doc.write(`if (!Array.isArray(${accessor})) return INVALID;`);\n    // Mirror the runtime's getTupleOptStart: find the first index where every subsequent slot accepts `undefined` (i.e. is optional on input). Anything shorter than this is too_small; trailing absent slots are legal.\n    const optinStart = getTupleOptStart(items, \"optin\");\n    const optoutStart = getTupleOptStart(items, \"optout\");\n    // Length bounds\n    if (rest) {\n        // With rest: minimum length is the last required input slot\n        doc.write(`if (${accessor}.length < ${optinStart}) return INVALID;`);\n    }\n    else {\n        // No rest: input must be in [optinStart, items.length]\n        doc.write(`if (${accessor}.length < ${optinStart} || ${accessor}.length > ${items.length}) return INVALID;`);\n    }\n    // Build the output in assignment order so absent optional-output tail slots can truncate while default/prefault slots still fill missing positions.\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = [];`);\n    // Validate and collect each fixed item\n    for (let i = 0; i < items.length; i++) {\n        const itemSchema = items[i];\n        if (i >= optoutStart) {\n            doc.write(`if (${outputVar}.length === ${i}) {`);\n            doc.indented((d) => {\n                d.write(`if (${i} < ${accessor}.length) {`);\n                d.indented((d2) => {\n                    const elemVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = ${accessor}[${i}];`);\n                    const elemOutput = compileChild(d2, ctx, itemSchema, elemVar);\n                    d2.write(`${outputVar}[${i}] = ${elemOutput};`);\n                });\n                d.write(`} else {`);\n                d.indented((d2) => {\n                    // Middle rung: absence supplies nothing in its place, so truncate rather than running the item on `undefined` and keeping what it invents. Mirrors the leading gate in `handleTupleResults`.\n                    if (dropsWhenAbsent(itemSchema)) {\n                        d2.write(`${outputVar}.length = ${i};`);\n                        return;\n                    }\n                    const elemVar = newVar(ctx);\n                    const branchVar = newVar(ctx);\n                    d2.write(`const ${elemVar} = undefined;`);\n                    d2.write(`const ${branchVar} = (() => {`);\n                    d2.indented((d3) => {\n                        const elemOutput = compileChild(d3, ctx, itemSchema, elemVar);\n                        d3.write(`return ${elemOutput};`);\n                    });\n                    d2.write(`})();`);\n                    d2.write(`if (${branchVar} === INVALID || ${branchVar} === undefined) ${outputVar}.length = ${i};`);\n                    d2.write(`else ${outputVar}[${i}] = ${branchVar};`);\n                });\n                d.write(`}`);\n            });\n            doc.write(`}`);\n        }\n        else {\n            const elemVar = newVar(ctx);\n            doc.write(`const ${elemVar} = ${accessor}[${i}];`);\n            const elemOutput = compileChild(doc, ctx, itemSchema, elemVar);\n            doc.write(`${outputVar}[${i}] = ${elemOutput};`);\n        }\n    }\n    // Validate and collect rest elements if present\n    if (rest) {\n        const iVar = newVar(ctx);\n        const elemVar = newVar(ctx);\n        doc.write(`for (let ${iVar} = ${items.length}; ${iVar} < ${accessor}.length; ${iVar}++) {`);\n        doc.indented((d) => {\n            d.write(`const ${elemVar} = ${accessor}[${iVar}];`);\n            const elemOutput = compileChild(d, ctx, rest, elemVar);\n            d.write(`${outputVar}[${iVar}] = ${elemOutput};`);\n        });\n        doc.write(`}`);\n    }\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1444)
                                                            value_1445 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1445)
                                                            value_1446 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1446)
                                                            def value_1447():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1447()
                                                                return _Function(fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18, invoke, clone, state._function_code(fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18), (state, ))
                                                            value_1448 = _roots.keep(value_1447())
                                                            value_1449 = _Cell(value_1448)
                                                            _stmt_stack[-1].append(value_1449)
                                                            value_1450 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1441, value_1442, value_1443, value_1444, value_1445, value_1446, value_1449)
                                                            _stmt_stack[-1].append(value_1450)
                                                            value_1451 = _Cell(value_1450)
                                                            _stmt_stack[-1].append(value_1451)
                                                            value_1452 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1452)
                                                            value_1453 = _Cell(value_1452)
                                                            _stmt_stack[-1].append(value_1453)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1454 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1455 = _Cell(value_1454)
                                                                    value_1456 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1457 = _Cell(value_1456)
                                                                    value_1458 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1459 = _Cell(value_1458)
                                                                    value_1460 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1461 = _Cell(value_1460)
                                                                    value_1462 = _Vector([value_1455, value_1457, value_1459, value_1461], 4)
                                                                    local_t2p_l863_185c50f04b_1462 = _roots.bind(_Cell(value_1462))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1464 = _roots.keep(local_t2p_l863_185c50f04b_1462)
                                                                value_1465 = value_1464
                                                            value_1466 = _Cell(value_1465)
                                                            _stmt_stack[-1].append(value_1466)
                                                            value_1467 = _Cell("generateTupleCheck")
                                                            _stmt_stack[-1].append(value_1467)
                                                            value_1468 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1468)
                                                            value_1469 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1451, value_1453, value_1466, value_1467, value_1468)
                                                            _stmt_stack[-1].append(value_1469)
                                                            local_t2p_l864_9b48ecaf9c_1469 = value_1469
                                                            _roots.scopes[-1].append(local_t2p_l864_9b48ecaf9c_1469)
                                                        with _roots.heap.statement_context:
                                                            value_1471 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1471)
                                                            value_1472 = _Cell(value_1471)
                                                            _stmt_stack[-1].append(value_1472)
                                                            value_1473 = local_t2p_l864_9b48ecaf9c_1469
                                                            value_1474 = _Cell(value_1473)
                                                            _stmt_stack[-1].append(value_1474)
                                                            value_1475 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1472, value_1474)
                                                        value_1476 = local_t2p_l864_9b48ecaf9c_1469
                                                        value_1477 = value_1476
                                                    value_1478 = _roots.keep(value_1477)
                                            _stmt_stack.append([])
                                            try:
                                                value_1479 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1479)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1479, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1440()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1480 = local_t2p_l809_89e6ac0d34_143
                                    value_1481 = value_1480 <= 25
                                    if value_1481:
                                        def value_1482():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1483 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:67990")
                                                            _stmt_stack[-1].append(value_1483)
                                                            value_1484 = _Cell("generateUnionCheck")
                                                            _stmt_stack[-1].append(value_1484)
                                                            value_1485 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1485)
                                                            value_1486 = _Cell("function generateUnionCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    const options = def.options;\n    if (def.discriminator) {\n        return generateDiscriminatedUnionCheck(doc, ctx, def, accessor);\n    }\n    // z.xor requires *exactly one* option to match. Match-counting in the fast path is only sound if every branch is exactly as strict as the runtime — any falsely-rejecting branch silently turns a multi-match rejection into an accept. Force the runtime for this rare combinator.\n    if (def.inclusive === false) {\n        throw new ZodCompileUnsupportedError(\"exclusive unions (z.xor)\");\n    }\n    if (options.length === 0) {\n        doc.write(\"return INVALID;\");\n        return accessor;\n    }\n    if (options.length === 1) {\n        return generateCheck(doc, ctx, options[0], accessor);\n    }\n    // Check if all options are bare literals - use Set optimization. A literal option carrying checks (e.g. .refine) must take the general path or the Set would accept values its checks reject.\n    const allLiterals = options.every((opt) => opt._zod.def.type === \"literal\" && !opt._zod.def.checks?.length);\n    if (allLiterals) {\n        const values = new Set(options.flatMap((opt) => opt._zod.def.values));\n        const valuesConst = addConstant(ctx, values);\n        doc.write(`if (!${valuesConst}.has(${accessor})) return INVALID;`);\n        return accessor;\n    }\n    // General case: try each option until one succeeds Use IIFEs that return the output or INVALID\n    const outputVar = newVar(ctx);\n    doc.write(`let ${outputVar};`);\n    for (let i = 0; i < options.length; i++) {\n        const opt = options[i];\n        if (i === 0) {\n            doc.write(`${outputVar} = (() => {`);\n        }\n        else {\n            doc.write(`if (${outputVar} === INVALID) ${outputVar} = (() => {`);\n        }\n        doc.indented((d) => {\n            // Generate check inside IIFE - returns INVALID on failure\n            const branchOutput = generateCheck(d, ctx, opt, accessor);\n            d.write(`return ${branchOutput};`);\n        });\n        doc.write(`})();`);\n    }\n    doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1486)
                                                            value_1487 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1487)
                                                            value_1488 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1488)
                                                            def value_1489():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1489()
                                                                return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_04a6ac09e2), (state, ))
                                                            value_1490 = _roots.keep(value_1489())
                                                            value_1491 = _Cell(value_1490)
                                                            _stmt_stack[-1].append(value_1491)
                                                            value_1492 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1483, value_1484, value_1485, value_1486, value_1487, value_1488, value_1491)
                                                            _stmt_stack[-1].append(value_1492)
                                                            value_1493 = _Cell(value_1492)
                                                            _stmt_stack[-1].append(value_1493)
                                                            value_1494 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1494)
                                                            value_1495 = _Cell(value_1494)
                                                            _stmt_stack[-1].append(value_1495)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1496 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1497 = _Cell(value_1496)
                                                                    value_1498 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1499 = _Cell(value_1498)
                                                                    value_1500 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1501 = _Cell(value_1500)
                                                                    value_1502 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1503 = _Cell(value_1502)
                                                                    value_1504 = _Vector([value_1497, value_1499, value_1501, value_1503], 4)
                                                                    local_t2p_l865_9958778c42_1504 = _roots.bind(_Cell(value_1504))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1506 = _roots.keep(local_t2p_l865_9958778c42_1504)
                                                                value_1507 = value_1506
                                                            value_1508 = _Cell(value_1507)
                                                            _stmt_stack[-1].append(value_1508)
                                                            value_1509 = _Cell("generateUnionCheck")
                                                            _stmt_stack[-1].append(value_1509)
                                                            value_1510 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1510)
                                                            value_1511 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1493, value_1495, value_1508, value_1509, value_1510)
                                                            _stmt_stack[-1].append(value_1511)
                                                            local_t2p_l866_cb98f1d38d_1511 = value_1511
                                                            _roots.scopes[-1].append(local_t2p_l866_cb98f1d38d_1511)
                                                        with _roots.heap.statement_context:
                                                            value_1513 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1513)
                                                            value_1514 = _Cell(value_1513)
                                                            _stmt_stack[-1].append(value_1514)
                                                            value_1515 = local_t2p_l866_cb98f1d38d_1511
                                                            value_1516 = _Cell(value_1515)
                                                            _stmt_stack[-1].append(value_1516)
                                                            value_1517 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1514, value_1516)
                                                        value_1518 = local_t2p_l866_cb98f1d38d_1511
                                                        value_1519 = value_1518
                                                    value_1520 = _roots.keep(value_1519)
                                            _stmt_stack.append([])
                                            try:
                                                value_1521 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1521)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1521, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1482()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1522 = local_t2p_l809_89e6ac0d34_143
                                    value_1523 = value_1522 <= 26
                                    if value_1523:
                                        def value_1524():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1525 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:72679")
                                                            _stmt_stack[-1].append(value_1525)
                                                            value_1526 = _Cell("generateIntersectionCheck")
                                                            _stmt_stack[-1].append(value_1526)
                                                            value_1527 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1527)
                                                            value_1528 = _Cell("function generateIntersectionCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // An unmergeable merge, and a child failing before the merge is even reached, both return INVALID for a case the interpreter answers with a throw.\n    ctx.definite = false;\n    const leftOutput = compileChild(doc, ctx, def.left, accessor);\n    const rightOutput = compileChild(doc, ctx, def.right, accessor);\n    // Hoist the runtime merge helper so recursive object/array merge semantics stay in one place. If the merge is invalid, return INVALID and let the runtime fallback construct canonical errors.\n    const mergeConst = addConstant(ctx, mergeValues);\n    const mergedVar = newVar(ctx);\n    doc.write(`const ${mergedVar} = ${mergeConst}(${leftOutput}, ${rightOutput});`);\n    doc.write(`if (!${mergedVar}.valid) return INVALID;`);\n    return `${mergedVar}.data`;\n}")
                                                            _stmt_stack[-1].append(value_1528)
                                                            value_1529 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1529)
                                                            value_1530 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1530)
                                                            def value_1531():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1531()
                                                                return _Function(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226, invoke, clone, state._function_code(unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_973f78d226), (state, ))
                                                            value_1532 = _roots.keep(value_1531())
                                                            value_1533 = _Cell(value_1532)
                                                            _stmt_stack[-1].append(value_1533)
                                                            value_1534 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1525, value_1526, value_1527, value_1528, value_1529, value_1530, value_1533)
                                                            _stmt_stack[-1].append(value_1534)
                                                            value_1535 = _Cell(value_1534)
                                                            _stmt_stack[-1].append(value_1535)
                                                            value_1536 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1536)
                                                            value_1537 = _Cell(value_1536)
                                                            _stmt_stack[-1].append(value_1537)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1538 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1539 = _Cell(value_1538)
                                                                    value_1540 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1541 = _Cell(value_1540)
                                                                    value_1542 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1543 = _Cell(value_1542)
                                                                    value_1544 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1545 = _Cell(value_1544)
                                                                    value_1546 = _Vector([value_1539, value_1541, value_1543, value_1545], 4)
                                                                    local_t2p_l867_d5f4830ac0_1546 = _roots.bind(_Cell(value_1546))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1548 = _roots.keep(local_t2p_l867_d5f4830ac0_1546)
                                                                value_1549 = value_1548
                                                            value_1550 = _Cell(value_1549)
                                                            _stmt_stack[-1].append(value_1550)
                                                            value_1551 = _Cell("generateIntersectionCheck")
                                                            _stmt_stack[-1].append(value_1551)
                                                            value_1552 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1552)
                                                            value_1553 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1535, value_1537, value_1550, value_1551, value_1552)
                                                            _stmt_stack[-1].append(value_1553)
                                                            local_t2p_l868_2819ecb2dc_1553 = value_1553
                                                            _roots.scopes[-1].append(local_t2p_l868_2819ecb2dc_1553)
                                                        with _roots.heap.statement_context:
                                                            value_1555 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1555)
                                                            value_1556 = _Cell(value_1555)
                                                            _stmt_stack[-1].append(value_1556)
                                                            value_1557 = local_t2p_l868_2819ecb2dc_1553
                                                            value_1558 = _Cell(value_1557)
                                                            _stmt_stack[-1].append(value_1558)
                                                            value_1559 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1556, value_1558)
                                                        value_1560 = local_t2p_l868_2819ecb2dc_1553
                                                        value_1561 = value_1560
                                                    value_1562 = _roots.keep(value_1561)
                                            _stmt_stack.append([])
                                            try:
                                                value_1563 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1563)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1563, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1524()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1564 = local_t2p_l809_89e6ac0d34_143
                                    value_1565 = value_1564 <= 27
                                    if value_1565:
                                        def value_1566():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1567 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:73554")
                                                            _stmt_stack[-1].append(value_1567)
                                                            value_1568 = _Cell("generateRecordCheck")
                                                            _stmt_stack[-1].append(value_1568)
                                                            value_1569 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1569)
                                                            value_1570 = _Cell("function generateRecordCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // Use util.isPlainObject (rejects Date, Map, Set, class instances, etc.) to match runtime behavior. Hoisted call instead of inline so this stays a single source of truth with the runtime parser.\n    const isPlainObjectConst = addConstant(ctx, util.isPlainObject);\n    doc.write(`if (!${isPlainObjectConst}(${accessor})) return INVALID;`);\n    const outputVar = newVar(ctx);\n    const kVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = {};`);\n    // Exhaustive record. The runtime gates this on `values && !def.partial`, since z.partialRecord keeps its value set but makes every key optional; a loose record passes unrecognized keys through, which the per-key scan cannot express.\n    const recordDef = def;\n    const keyValues = recordDef.partial ? undefined : def.keyType._zod.values;\n    if (keyValues) {\n        const inputKeys = [];\n        for (const key of keyValues) {\n            if (!(typeof key === \"string\" || typeof key === \"number\" || typeof key === \"symbol\")) {\n                throw new ZodCompileUnsupportedError(`record key value ${String(key)}`);\n            }\n            const inputKey = typeof key === \"number\" ? key.toString() : key;\n            if (inputKey === \"__proto__\") {\n                // `out[\"__proto__\"] = v` would hit the prototype setter on the output.\n                throw new ZodCompileUnsupportedError('record key \"__proto__\"');\n            }\n            inputKeys.push(inputKey);\n            const keyConst = addConstant(ctx, key);\n            const outKey = generateCheck(doc, ctx, def.keyType, keyConst);\n            // Read the property once. Passing the raw expression let compileChild validate one read while the output write performed a second, so a getter could hand back a value nothing had checked.\n            const valueVar = newVar(ctx);\n            doc.write(`const ${valueVar} = ${accessor}[${literalPropertyKey(ctx, inputKey)}];`);\n            const valOutput = compileChild(doc, ctx, def.valueType, valueVar);\n            doc.write(`${outputVar}[${outKey}] = ${valOutput};`);\n        }\n        // `mode: \"loose\"` changes only what happens to unrecognized keys, so it belongs here rather than the per-present-key scan. Passing them through matches the runtime, which skips `__proto__`.\n        const knownKeysConst = addConstant(ctx, new Set(inputKeys));\n        doc.write(`for (const ${kVar} in ${accessor}) {`);\n        doc.indented((d) => {\n            d.write(`if (${knownKeysConst}.has(${kVar})) continue;`);\n            if (recordDef.mode === \"loose\") {\n                d.write(`if (${kVar} !== \"__proto__\") ${outputVar}[${kVar}] = ${accessor}[${kVar}];`);\n            }\n            else {\n                d.write(`return INVALID;`);\n            }\n        });\n        doc.write(`}`);\n        return outputVar;\n    }\n    // The bare-string shortcut below only tests `typeof key === \"string\"`, so it\n    // is correct exclusively for a `z.string()` carrying nothing else. A string\n    // *format* lives on the def rather than in `checks` — `z.record(z.email(), …)`\n    // reads as a plain string here — and coercion rewrites the key, so both have\n    // to take the general path or the shortcut accepts keys the runtime rejects.\n    const keyDef = def.keyType._zod.def;\n    const keyIsBareString = keyDef.type === \"string\" && keyDef.format === undefined && !keyDef.coerce && (keyDef.checks?.length ?? 0) === 0;\n    if (!keyIsBareString) {\n        // A key schema with no value set is a constraint every key must satisfy\n        // (`z.email()`, `z.string().min(3)`, `z.number()`, a template literal).\n        // The runtime runs it against each own enumerable key and writes the value\n        // under the key it produced, so compile it once and call it per key.\n        const isLoose = def.mode === \"loose\";\n        // the key compiles in its own context, so carry its verdict out: a key schema that can answer INVALID undecidably makes this validator undecidable too\n        const keyFn = compileFn(def.keyType);\n        if (keyFn.definite === false)\n            ctx.definite = false;\n        const keyFast = addConstant(ctx, keyFn);\n        const numericConst = addConstant(ctx, regexes.number);\n        const outKeyVar = newVar(ctx);\n        // the body runs once per string key and once per symbol key, since a key schema can accept symbols\n        emitOwnKeys(doc, ctx, accessor, kVar, (d) => {\n            d.write(`let ${outKeyVar} = ${keyFast}(${kVar});`);\n            // Numeric-string retry, mirroring the runtime: a key the schema rejects as a string is tried again as a number, so z.record(z.number(), …) matches the numeric keys JavaScript stringified on the way in.\n            d.write(`if (${outKeyVar} === INVALID && typeof ${kVar} === \"string\" && ${numericConst}.test(${kVar})) ${outKeyVar} = ${keyFast}(Number(${kVar}));`);\n            if (isLoose) {\n                // A loose record keeps a key its schema rejects, copying the value across unvalidated rather than failing the parse.\n                d.write(`if (${outKeyVar} === INVALID) { ${outputVar}[${kVar}] = ${accessor}[${kVar}]; continue; }`);\n            }\n            else {\n                d.write(`if (${outKeyVar} === INVALID) return INVALID;`);\n            }\n            // The guard above tested the input key, but the schema can normalize an ordinary key into __proto__; re-check the one actually written under.\n            d.write(`if (${outKeyVar} === \"__proto__\") continue;`);\n            // Read once: the raw expression would be evaluated again by the output write below, so an accessor could return an unvalidated second value.\n            const valueVar = newVar(ctx);\n            d.write(`const ${valueVar} = ${accessor}[${kVar}];`);\n            const valOutput = compileChild(d, ctx, def.valueType, valueVar);\n            d.write(`${outputVar}[${outKeyVar}] = ${valOutput};`);\n        });\n        return outputVar;\n    }\n    // Plain z.string() keys: every own enumerable string key's value is validated, and an own enumerable symbol key fails the string key schema, as it does in the runtime's Reflect.ownKeys walk.\n    emitOwnKeys(doc, ctx, accessor, kVar, (d) => {\n        d.write(`const ${valVar} = ${accessor}[${kVar}];`);\n        const valOutput = compileChild(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}[${kVar}] = ${valOutput};`);\n    }, `return INVALID;`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1570)
                                                            value_1571 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1571)
                                                            value_1572 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1572)
                                                            def value_1573():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1573()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_2580b90038), (state, ))
                                                            value_1574 = _roots.keep(value_1573())
                                                            value_1575 = _Cell(value_1574)
                                                            _stmt_stack[-1].append(value_1575)
                                                            value_1576 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1567, value_1568, value_1569, value_1570, value_1571, value_1572, value_1575)
                                                            _stmt_stack[-1].append(value_1576)
                                                            value_1577 = _Cell(value_1576)
                                                            _stmt_stack[-1].append(value_1577)
                                                            value_1578 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1578)
                                                            value_1579 = _Cell(value_1578)
                                                            _stmt_stack[-1].append(value_1579)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1580 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1581 = _Cell(value_1580)
                                                                    value_1582 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1583 = _Cell(value_1582)
                                                                    value_1584 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1585 = _Cell(value_1584)
                                                                    value_1586 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1587 = _Cell(value_1586)
                                                                    value_1588 = _Vector([value_1581, value_1583, value_1585, value_1587], 4)
                                                                    local_t2p_l869_068c6b426f_1588 = _roots.bind(_Cell(value_1588))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1590 = _roots.keep(local_t2p_l869_068c6b426f_1588)
                                                                value_1591 = value_1590
                                                            value_1592 = _Cell(value_1591)
                                                            _stmt_stack[-1].append(value_1592)
                                                            value_1593 = _Cell("generateRecordCheck")
                                                            _stmt_stack[-1].append(value_1593)
                                                            value_1594 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1594)
                                                            value_1595 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1577, value_1579, value_1592, value_1593, value_1594)
                                                            _stmt_stack[-1].append(value_1595)
                                                            local_t2p_l870_1c97df3b8c_1595 = value_1595
                                                            _roots.scopes[-1].append(local_t2p_l870_1c97df3b8c_1595)
                                                        with _roots.heap.statement_context:
                                                            value_1597 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1597)
                                                            value_1598 = _Cell(value_1597)
                                                            _stmt_stack[-1].append(value_1598)
                                                            value_1599 = local_t2p_l870_1c97df3b8c_1595
                                                            value_1600 = _Cell(value_1599)
                                                            _stmt_stack[-1].append(value_1600)
                                                            value_1601 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1598, value_1600)
                                                        value_1602 = local_t2p_l870_1c97df3b8c_1595
                                                        value_1603 = value_1602
                                                    value_1604 = _roots.keep(value_1603)
                                            _stmt_stack.append([])
                                            try:
                                                value_1605 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1605)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1605, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1566()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1606 = local_t2p_l809_89e6ac0d34_143
                                    value_1607 = value_1606 <= 28
                                    if value_1607:
                                        def value_1608():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1609 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:82061")
                                                            _stmt_stack[-1].append(value_1609)
                                                            value_1610 = _Cell("generateMapCheck")
                                                            _stmt_stack[-1].append(value_1610)
                                                            value_1611 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1611)
                                                            value_1612 = _Cell("function generateMapCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    doc.write(`if (!(${accessor} instanceof Map)) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.size`);\n    const outputVar = newVar(ctx);\n    const kVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = new Map();`);\n    doc.write(`for (const [${kVar}, ${valVar}] of ${accessor}) {`);\n    doc.indented((d) => {\n        const keyOutput = generateCheck(d, ctx, def.keyType, kVar);\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.set(${keyOutput}, ${valOutput});`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1612)
                                                            value_1613 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1613)
                                                            value_1614 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1614)
                                                            def value_1615():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1615()
                                                                return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_390fcccadc), (state, ))
                                                            value_1616 = _roots.keep(value_1615())
                                                            value_1617 = _Cell(value_1616)
                                                            _stmt_stack[-1].append(value_1617)
                                                            value_1618 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1609, value_1610, value_1611, value_1612, value_1613, value_1614, value_1617)
                                                            _stmt_stack[-1].append(value_1618)
                                                            value_1619 = _Cell(value_1618)
                                                            _stmt_stack[-1].append(value_1619)
                                                            value_1620 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1620)
                                                            value_1621 = _Cell(value_1620)
                                                            _stmt_stack[-1].append(value_1621)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1622 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1623 = _Cell(value_1622)
                                                                    value_1624 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1625 = _Cell(value_1624)
                                                                    value_1626 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1627 = _Cell(value_1626)
                                                                    value_1628 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1629 = _Cell(value_1628)
                                                                    value_1630 = _Vector([value_1623, value_1625, value_1627, value_1629], 4)
                                                                    local_t2p_l871_93477ab4a2_1630 = _roots.bind(_Cell(value_1630))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1632 = _roots.keep(local_t2p_l871_93477ab4a2_1630)
                                                                value_1633 = value_1632
                                                            value_1634 = _Cell(value_1633)
                                                            _stmt_stack[-1].append(value_1634)
                                                            value_1635 = _Cell("generateMapCheck")
                                                            _stmt_stack[-1].append(value_1635)
                                                            value_1636 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1636)
                                                            value_1637 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1619, value_1621, value_1634, value_1635, value_1636)
                                                            _stmt_stack[-1].append(value_1637)
                                                            local_t2p_l872_b37558516d_1637 = value_1637
                                                            _roots.scopes[-1].append(local_t2p_l872_b37558516d_1637)
                                                        with _roots.heap.statement_context:
                                                            value_1639 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1639)
                                                            value_1640 = _Cell(value_1639)
                                                            _stmt_stack[-1].append(value_1640)
                                                            value_1641 = local_t2p_l872_b37558516d_1637
                                                            value_1642 = _Cell(value_1641)
                                                            _stmt_stack[-1].append(value_1642)
                                                            value_1643 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1640, value_1642)
                                                        value_1644 = local_t2p_l872_b37558516d_1637
                                                        value_1645 = value_1644
                                                    value_1646 = _roots.keep(value_1645)
                                            _stmt_stack.append([])
                                            try:
                                                value_1647 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1647)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1647, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1608()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1648 = local_t2p_l809_89e6ac0d34_143
                                    value_1649 = value_1648 <= 29
                                    if value_1649:
                                        def value_1650():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1651 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:82773")
                                                            _stmt_stack[-1].append(value_1651)
                                                            value_1652 = _Cell("generateSetCheck")
                                                            _stmt_stack[-1].append(value_1652)
                                                            value_1653 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1653)
                                                            value_1654 = _Cell("function generateSetCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    doc.write(`if (!(${accessor} instanceof Set)) return INVALID;`);\n    generateSizeGate(doc, schema, `${accessor}.size`);\n    const outputVar = newVar(ctx);\n    const valVar = newVar(ctx);\n    doc.write(`const ${outputVar} = new Set();`);\n    doc.write(`for (const ${valVar} of ${accessor}) {`);\n    doc.indented((d) => {\n        const valOutput = generateCheck(d, ctx, def.valueType, valVar);\n        d.write(`${outputVar}.add(${valOutput});`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1654)
                                                            value_1655 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1655)
                                                            value_1656 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1656)
                                                            def value_1657():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1657()
                                                                return _Function(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e, invoke, clone, state._function_code(unit_20d5a04e0279.fn____npm_cache_packages_e149b34141797f1bdf_aa07c31c9e), (state, ))
                                                            value_1658 = _roots.keep(value_1657())
                                                            value_1659 = _Cell(value_1658)
                                                            _stmt_stack[-1].append(value_1659)
                                                            value_1660 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1651, value_1652, value_1653, value_1654, value_1655, value_1656, value_1659)
                                                            _stmt_stack[-1].append(value_1660)
                                                            value_1661 = _Cell(value_1660)
                                                            _stmt_stack[-1].append(value_1661)
                                                            value_1662 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1662)
                                                            value_1663 = _Cell(value_1662)
                                                            _stmt_stack[-1].append(value_1663)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1664 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1665 = _Cell(value_1664)
                                                                    value_1666 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1667 = _Cell(value_1666)
                                                                    value_1668 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1669 = _Cell(value_1668)
                                                                    value_1670 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1671 = _Cell(value_1670)
                                                                    value_1672 = _Vector([value_1665, value_1667, value_1669, value_1671], 4)
                                                                    local_t2p_l873_0f0d041dcc_1672 = _roots.bind(_Cell(value_1672))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1674 = _roots.keep(local_t2p_l873_0f0d041dcc_1672)
                                                                value_1675 = value_1674
                                                            value_1676 = _Cell(value_1675)
                                                            _stmt_stack[-1].append(value_1676)
                                                            value_1677 = _Cell("generateSetCheck")
                                                            _stmt_stack[-1].append(value_1677)
                                                            value_1678 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1678)
                                                            value_1679 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1661, value_1663, value_1676, value_1677, value_1678)
                                                            _stmt_stack[-1].append(value_1679)
                                                            local_t2p_l874_6b05b47c9c_1679 = value_1679
                                                            _roots.scopes[-1].append(local_t2p_l874_6b05b47c9c_1679)
                                                        with _roots.heap.statement_context:
                                                            value_1681 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1681)
                                                            value_1682 = _Cell(value_1681)
                                                            _stmt_stack[-1].append(value_1682)
                                                            value_1683 = local_t2p_l874_6b05b47c9c_1679
                                                            value_1684 = _Cell(value_1683)
                                                            _stmt_stack[-1].append(value_1684)
                                                            value_1685 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1682, value_1684)
                                                        value_1686 = local_t2p_l874_6b05b47c9c_1679
                                                        value_1687 = value_1686
                                                    value_1688 = _roots.keep(value_1687)
                                            _stmt_stack.append([])
                                            try:
                                                value_1689 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1689)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1689, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1650()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1690 = local_t2p_l809_89e6ac0d34_143
                                    value_1691 = value_1690 <= 30
                                    if value_1691:
                                        def value_1692():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1693 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:83362")
                                                            _stmt_stack[-1].append(value_1693)
                                                            value_1694 = _Cell("generateFileCheck")
                                                            _stmt_stack[-1].append(value_1694)
                                                            value_1695 = _Cell(2.0)
                                                            _stmt_stack[-1].append(value_1695)
                                                            value_1696 = _Cell("function generateFileCheck(doc, accessor) {\n    // Runtime $ZodFile is a bare `instanceof File`, including the implicit global lookup. The previous duck-typed fallback accepted arbitrary {name, size} objects in File-less environments — behavior the runtime never had.\n    doc.write(`if (!(${accessor} instanceof File)) return INVALID;`);\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1696)
                                                            value_1697 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1697)
                                                            value_1698 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1698)
                                                            def value_1699():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1699()
                                                                return _Function(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e, invoke, clone, state._function_code(unit_116b1926e7a0.fn____npm_cache_packages_e149b34141797f1bdf_e3ba3ae83e), (state, ))
                                                            value_1700 = _roots.keep(value_1699())
                                                            value_1701 = _Cell(value_1700)
                                                            _stmt_stack[-1].append(value_1701)
                                                            value_1702 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1693, value_1694, value_1695, value_1696, value_1697, value_1698, value_1701)
                                                            _stmt_stack[-1].append(value_1702)
                                                            value_1703 = _Cell(value_1702)
                                                            _stmt_stack[-1].append(value_1703)
                                                            value_1704 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1704)
                                                            value_1705 = _Cell(value_1704)
                                                            _stmt_stack[-1].append(value_1705)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1706 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1707 = _Cell(value_1706)
                                                                    value_1708 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1709 = _Cell(value_1708)
                                                                    value_1710 = _Vector([value_1707, value_1709], 2)
                                                                    local_t2p_l875_a1e9e482e6_1710 = _roots.bind(_Cell(value_1710))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1712 = _roots.keep(local_t2p_l875_a1e9e482e6_1710)
                                                                value_1713 = value_1712
                                                            value_1714 = _Cell(value_1713)
                                                            _stmt_stack[-1].append(value_1714)
                                                            value_1715 = _Cell("generateFileCheck")
                                                            _stmt_stack[-1].append(value_1715)
                                                            value_1716 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1716)
                                                            value_1717 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1703, value_1705, value_1714, value_1715, value_1716)
                                                            _stmt_stack[-1].append(value_1717)
                                                            local_t2p_l876_47a0f54ff9_1717 = value_1717
                                                            _roots.scopes[-1].append(local_t2p_l876_47a0f54ff9_1717)
                                                        with _roots.heap.statement_context:
                                                            value_1719 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1719)
                                                            value_1720 = _Cell(value_1719)
                                                            _stmt_stack[-1].append(value_1720)
                                                            value_1721 = local_t2p_l876_47a0f54ff9_1717
                                                            value_1722 = _Cell(value_1721)
                                                            _stmt_stack[-1].append(value_1722)
                                                            value_1723 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1720, value_1722)
                                                        value_1724 = local_t2p_l876_47a0f54ff9_1717
                                                        value_1725 = value_1724
                                                    value_1726 = _roots.keep(value_1725)
                                            _stmt_stack.append([])
                                            try:
                                                value_1727 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1727)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1727, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1692()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1728 = local_t2p_l809_89e6ac0d34_143
                                    value_1729 = value_1728 <= 31
                                    if value_1729:
                                        def value_1730():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1731 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:83725")
                                                            _stmt_stack[-1].append(value_1731)
                                                            value_1732 = _Cell("generateTemplateLiteralCheck")
                                                            _stmt_stack[-1].append(value_1732)
                                                            value_1733 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1733)
                                                            value_1734 = _Cell("function generateTemplateLiteralCheck(doc, ctx, schema, accessor) {\n    doc.write(`if (typeof ${accessor} !== \"string\") return INVALID;`);\n    // Template literal schemas have a pre-computed pattern in _zod.pattern\n    const pattern = schema._zod.pattern;\n    if (pattern) {\n        const patternConst = addConstant(ctx, pattern);\n        doc.write(`${patternConst}.lastIndex = 0;`);\n        doc.write(`if (!${patternConst}.test(${accessor})) return INVALID;`);\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1734)
                                                            value_1735 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1735)
                                                            value_1736 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1736)
                                                            def value_1737():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1737()
                                                                return _Function(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c, invoke, clone, state._function_code(unit_932fa0dc201b.fn____npm_cache_packages_e149b34141797f1bdf_6e56b03e3c), (state, ))
                                                            value_1738 = _roots.keep(value_1737())
                                                            value_1739 = _Cell(value_1738)
                                                            _stmt_stack[-1].append(value_1739)
                                                            value_1740 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1731, value_1732, value_1733, value_1734, value_1735, value_1736, value_1739)
                                                            _stmt_stack[-1].append(value_1740)
                                                            value_1741 = _Cell(value_1740)
                                                            _stmt_stack[-1].append(value_1741)
                                                            value_1742 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1742)
                                                            value_1743 = _Cell(value_1742)
                                                            _stmt_stack[-1].append(value_1743)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1744 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1745 = _Cell(value_1744)
                                                                    value_1746 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1747 = _Cell(value_1746)
                                                                    value_1748 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1749 = _Cell(value_1748)
                                                                    value_1750 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1751 = _Cell(value_1750)
                                                                    value_1752 = _Vector([value_1745, value_1747, value_1749, value_1751], 4)
                                                                    local_t2p_l877_419d30831f_1752 = _roots.bind(_Cell(value_1752))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1754 = _roots.keep(local_t2p_l877_419d30831f_1752)
                                                                value_1755 = value_1754
                                                            value_1756 = _Cell(value_1755)
                                                            _stmt_stack[-1].append(value_1756)
                                                            value_1757 = _Cell("generateTemplateLiteralCheck")
                                                            _stmt_stack[-1].append(value_1757)
                                                            value_1758 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1758)
                                                            value_1759 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1741, value_1743, value_1756, value_1757, value_1758)
                                                            _stmt_stack[-1].append(value_1759)
                                                            local_t2p_l878_8a378dbd45_1759 = value_1759
                                                            _roots.scopes[-1].append(local_t2p_l878_8a378dbd45_1759)
                                                        with _roots.heap.statement_context:
                                                            value_1761 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1761)
                                                            value_1762 = _Cell(value_1761)
                                                            _stmt_stack[-1].append(value_1762)
                                                            value_1763 = local_t2p_l878_8a378dbd45_1759
                                                            value_1764 = _Cell(value_1763)
                                                            _stmt_stack[-1].append(value_1764)
                                                            value_1765 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1762, value_1764)
                                                        value_1766 = local_t2p_l878_8a378dbd45_1759
                                                        value_1767 = value_1766
                                                    value_1768 = _roots.keep(value_1767)
                                            _stmt_stack.append([])
                                            try:
                                                value_1769 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1769)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1769, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1730()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1770 = local_t2p_l809_89e6ac0d34_143
                                    value_1771 = value_1770 <= 32
                                    if value_1771:
                                        def value_1772():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1773 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:84216")
                                                            _stmt_stack[-1].append(value_1773)
                                                            value_1774 = _Cell("generateLazyCheck")
                                                            _stmt_stack[-1].append(value_1774)
                                                            value_1775 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1775)
                                                            value_1776 = _Cell("function generateLazyCheck(doc, ctx, schema, accessor) {\n    // For lazy schemas, we use a cached parser that falls back to runtime Zod parsing This handles recursive schemas correctly by avoiding infinite compilation loops\n    const def = schema._zod.def;\n    const getterConst = addUserConstant(ctx, def.getter);\n    const cacheConst = addConstant(ctx, { parser: null });\n    doc.write(`if (!${cacheConst}.parser) {`);\n    doc.indented((d) => {\n        d.write(`const inner = ${getterConst}();`);\n        d.write(`${cacheConst}.parser = function(input) {`);\n        d.indented((d2) => {\n            // Use runtime Zod parsing - this correctly handles recursive schemas Pass an empty ctx like runtimeRun does — runtime parsers read ctx.skipChecks/ctx.direction unconditionally and crash on undefined.\n            d2.write(`const result = inner._zod.run({ value: input, issues: [] }, {});`);\n            d2.write(`return result.issues.length === 0 ? result.value : INVALID;`);\n        });\n        d.write(`};`);\n    });\n    doc.write(`}`);\n    const outputVar = newVar(ctx);\n    doc.write(`const ${outputVar} = ${cacheConst}.parser(${accessor});`);\n    doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1776)
                                                            value_1777 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1777)
                                                            value_1778 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1778)
                                                            def value_1779():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1779()
                                                                return _Function(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5, invoke, clone, state._function_code(unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_de894f4ee5), (state, ))
                                                            value_1780 = _roots.keep(value_1779())
                                                            value_1781 = _Cell(value_1780)
                                                            _stmt_stack[-1].append(value_1781)
                                                            value_1782 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1773, value_1774, value_1775, value_1776, value_1777, value_1778, value_1781)
                                                            _stmt_stack[-1].append(value_1782)
                                                            value_1783 = _Cell(value_1782)
                                                            _stmt_stack[-1].append(value_1783)
                                                            value_1784 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1784)
                                                            value_1785 = _Cell(value_1784)
                                                            _stmt_stack[-1].append(value_1785)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1786 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1787 = _Cell(value_1786)
                                                                    value_1788 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1789 = _Cell(value_1788)
                                                                    value_1790 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1791 = _Cell(value_1790)
                                                                    value_1792 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1793 = _Cell(value_1792)
                                                                    value_1794 = _Vector([value_1787, value_1789, value_1791, value_1793], 4)
                                                                    local_t2p_l879_00509f165a_1794 = _roots.bind(_Cell(value_1794))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1796 = _roots.keep(local_t2p_l879_00509f165a_1794)
                                                                value_1797 = value_1796
                                                            value_1798 = _Cell(value_1797)
                                                            _stmt_stack[-1].append(value_1798)
                                                            value_1799 = _Cell("generateLazyCheck")
                                                            _stmt_stack[-1].append(value_1799)
                                                            value_1800 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1800)
                                                            value_1801 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1783, value_1785, value_1798, value_1799, value_1800)
                                                            _stmt_stack[-1].append(value_1801)
                                                            local_t2p_l880_52670afae0_1801 = value_1801
                                                            _roots.scopes[-1].append(local_t2p_l880_52670afae0_1801)
                                                        with _roots.heap.statement_context:
                                                            value_1803 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1803)
                                                            value_1804 = _Cell(value_1803)
                                                            _stmt_stack[-1].append(value_1804)
                                                            value_1805 = local_t2p_l880_52670afae0_1801
                                                            value_1806 = _Cell(value_1805)
                                                            _stmt_stack[-1].append(value_1806)
                                                            value_1807 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1804, value_1806)
                                                        value_1808 = local_t2p_l880_52670afae0_1801
                                                        value_1809 = value_1808
                                                    value_1810 = _roots.keep(value_1809)
                                            _stmt_stack.append([])
                                            try:
                                                value_1811 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1811)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1811, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1772()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1812 = local_t2p_l809_89e6ac0d34_143
                                    value_1813 = value_1812 <= 33
                                    if value_1813:
                                        def value_1814():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1815 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:85455")
                                                            _stmt_stack[-1].append(value_1815)
                                                            value_1816 = _Cell("generatePipeCheck")
                                                            _stmt_stack[-1].append(value_1816)
                                                            value_1817 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1817)
                                                            value_1818 = _Cell("function generatePipeCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // Validate input type first\n    const inputOutput = generateCheck(doc, ctx, def.in, accessor);\n    if (def.transform) {\n        // Apply transform and validate output. The transform may read its second `payload` argument (codec transforms like z.stringbool() push issues there) so wrap the call in a helper that spoofs a payload. Pushed issues signal INVALID and the wrapper falls back to the runtime, and a plain function handing back a promise answers INVALID too — union parity, but not a decidable rejection at the top level.\n        if (isAsyncFunction(def.transform)) {\n            throw new ZodCompileAsyncError(\"z.compile: async transforms in pipes are not supported\");\n        }\n        const transformFn = def.transform;\n        const helperFn = (value) => {\n            // `addIssue` has to be here: a transform reporting through it is reporting, not failing. Without it the call threw a TypeError that the old catch swallowed into a fallback, so every ctx.addIssue transform quietly lost its fast path and the real error was never visible.\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // A throw is deliberately not caught. The interpreter lets one propagate out of the whole parse; swallowing it into INVALID turned a thrown error into a merely-rejected union branch, so a later branch answered instead.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        };\n        const helperConst = addUserConstant(ctx, helperFn);\n        const transformedVar = newVar(ctx);\n        doc.write(`const ${transformedVar} = ${helperConst}(${inputOutput});`);\n        doc.write(`if (${transformedVar} === INVALID) return INVALID;`);\n        return generateCheck(doc, ctx, def.out, transformedVar);\n    }\n    else {\n        // No transform - validate output type on same value\n        return generateCheck(doc, ctx, def.out, inputOutput);\n    }\n}")
                                                            _stmt_stack[-1].append(value_1818)
                                                            value_1819 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1819)
                                                            value_1820 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1820)
                                                            def value_1821():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1821()
                                                                return _Function(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced, invoke, clone, state._function_code(unit_444b26dc5b65.fn____npm_cache_packages_e149b34141797f1bdf_014d640ced), (state, ))
                                                            value_1822 = _roots.keep(value_1821())
                                                            value_1823 = _Cell(value_1822)
                                                            _stmt_stack[-1].append(value_1823)
                                                            value_1824 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1815, value_1816, value_1817, value_1818, value_1819, value_1820, value_1823)
                                                            _stmt_stack[-1].append(value_1824)
                                                            value_1825 = _Cell(value_1824)
                                                            _stmt_stack[-1].append(value_1825)
                                                            value_1826 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1826)
                                                            value_1827 = _Cell(value_1826)
                                                            _stmt_stack[-1].append(value_1827)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1828 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1829 = _Cell(value_1828)
                                                                    value_1830 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1831 = _Cell(value_1830)
                                                                    value_1832 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1833 = _Cell(value_1832)
                                                                    value_1834 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1835 = _Cell(value_1834)
                                                                    value_1836 = _Vector([value_1829, value_1831, value_1833, value_1835], 4)
                                                                    local_t2p_l881_b4a7eb71be_1836 = _roots.bind(_Cell(value_1836))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1838 = _roots.keep(local_t2p_l881_b4a7eb71be_1836)
                                                                value_1839 = value_1838
                                                            value_1840 = _Cell(value_1839)
                                                            _stmt_stack[-1].append(value_1840)
                                                            value_1841 = _Cell("generatePipeCheck")
                                                            _stmt_stack[-1].append(value_1841)
                                                            value_1842 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1842)
                                                            value_1843 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1825, value_1827, value_1840, value_1841, value_1842)
                                                            _stmt_stack[-1].append(value_1843)
                                                            local_t2p_l882_9d551eadc5_1843 = value_1843
                                                            _roots.scopes[-1].append(local_t2p_l882_9d551eadc5_1843)
                                                        with _roots.heap.statement_context:
                                                            value_1845 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1845)
                                                            value_1846 = _Cell(value_1845)
                                                            _stmt_stack[-1].append(value_1846)
                                                            value_1847 = local_t2p_l882_9d551eadc5_1843
                                                            value_1848 = _Cell(value_1847)
                                                            _stmt_stack[-1].append(value_1848)
                                                            value_1849 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1846, value_1848)
                                                        value_1850 = local_t2p_l882_9d551eadc5_1843
                                                        value_1851 = value_1850
                                                    value_1852 = _roots.keep(value_1851)
                                            _stmt_stack.append([])
                                            try:
                                                value_1853 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1853)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1853, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1814()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1854 = local_t2p_l809_89e6ac0d34_143
                                    value_1855 = value_1854 <= 34
                                    if value_1855:
                                        def value_1856():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1857 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:87782")
                                                            _stmt_stack[-1].append(value_1857)
                                                            value_1858 = _Cell("generateCustomCheck")
                                                            _stmt_stack[-1].append(value_1858)
                                                            value_1859 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1859)
                                                            value_1860 = _Cell("function generateCustomCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    if (def.fn) {\n        // Check for async function\n        if (isAsyncFunction(def.fn)) {\n            throw new ZodCompileAsyncError(\"z.compile: async custom predicates are not supported\");\n        }\n        // Custom schema with a predicate function (e.g. z.instanceof). `isAsyncFunction` above is syntactic, so a plain function returning a promise reaches here, and a promise is truthy — it would read as a pass where the interpreter throws.\n        const fnConst = addUserConstant(ctx, def.fn);\n        const throwAsyncConst = addConstant(ctx, throwAsync);\n        const resVar = newVar(ctx);\n        doc.write(`const ${resVar} = ${fnConst}(${accessor});`);\n        doc.write(`if (${resVar} instanceof Promise) ${throwAsyncConst}();`);\n        doc.write(`if (!${resVar}) return INVALID;`);\n    }\n    else {\n        throw new ZodCompileUnsupportedError(\"custom schema without a predicate function\");\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1860)
                                                            value_1861 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1861)
                                                            value_1862 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1862)
                                                            def value_1863():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1863()
                                                                return _Function(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9, invoke, clone, state._function_code(unit_b33c606c9e38.fn____npm_cache_packages_e149b34141797f1bdf_a629dcdca9), (state, ))
                                                            value_1864 = _roots.keep(value_1863())
                                                            value_1865 = _Cell(value_1864)
                                                            _stmt_stack[-1].append(value_1865)
                                                            value_1866 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1857, value_1858, value_1859, value_1860, value_1861, value_1862, value_1865)
                                                            _stmt_stack[-1].append(value_1866)
                                                            value_1867 = _Cell(value_1866)
                                                            _stmt_stack[-1].append(value_1867)
                                                            value_1868 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1868)
                                                            value_1869 = _Cell(value_1868)
                                                            _stmt_stack[-1].append(value_1869)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1870 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1871 = _Cell(value_1870)
                                                                    value_1872 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1873 = _Cell(value_1872)
                                                                    value_1874 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1875 = _Cell(value_1874)
                                                                    value_1876 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1877 = _Cell(value_1876)
                                                                    value_1878 = _Vector([value_1871, value_1873, value_1875, value_1877], 4)
                                                                    local_t2p_l883_04753322ef_1878 = _roots.bind(_Cell(value_1878))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1880 = _roots.keep(local_t2p_l883_04753322ef_1878)
                                                                value_1881 = value_1880
                                                            value_1882 = _Cell(value_1881)
                                                            _stmt_stack[-1].append(value_1882)
                                                            value_1883 = _Cell("generateCustomCheck")
                                                            _stmt_stack[-1].append(value_1883)
                                                            value_1884 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1884)
                                                            value_1885 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1867, value_1869, value_1882, value_1883, value_1884)
                                                            _stmt_stack[-1].append(value_1885)
                                                            local_t2p_l884_c044311f5f_1885 = value_1885
                                                            _roots.scopes[-1].append(local_t2p_l884_c044311f5f_1885)
                                                        with _roots.heap.statement_context:
                                                            value_1887 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1887)
                                                            value_1888 = _Cell(value_1887)
                                                            _stmt_stack[-1].append(value_1888)
                                                            value_1889 = local_t2p_l884_c044311f5f_1885
                                                            value_1890 = _Cell(value_1889)
                                                            _stmt_stack[-1].append(value_1890)
                                                            value_1891 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1888, value_1890)
                                                        value_1892 = local_t2p_l884_c044311f5f_1885
                                                        value_1893 = value_1892
                                                    value_1894 = _roots.keep(value_1893)
                                            _stmt_stack.append([])
                                            try:
                                                value_1895 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1895)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1895, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1856()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1896 = local_t2p_l809_89e6ac0d34_143
                                    value_1897 = value_1896 <= 35
                                    if value_1897:
                                        def value_1898():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1899 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:90787")
                                                            _stmt_stack[-1].append(value_1899)
                                                            value_1900 = _Cell("generateTransformCheck")
                                                            _stmt_stack[-1].append(value_1900)
                                                            value_1901 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1901)
                                                            value_1902 = _Cell("function generateTransformCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    if (def.transform) {\n        // Check for async transform\n        if (isAsyncFunction(def.transform)) {\n            throw new ZodCompileAsyncError(\"z.compile: async transforms are not supported\");\n        }\n        // Create a helper that runs the transform and returns the result or INVALID on error\n        const transformFn = def.transform;\n        const helperFn = (value) => {\n            const fakePayload = { value, issues: [], addIssue: pushIssue };\n            // As in the pipe helper: a throw propagates, because the interpreter lets it out of the whole parse rather than treating it as a failed branch.\n            const result = transformFn(value, fakePayload);\n            if (result instanceof Promise)\n                return INVALID;\n            return fakePayload.issues.length === 0 ? result : INVALID;\n        };\n        const helperConst = addUserConstant(ctx, helperFn);\n        const outputVar = newVar(ctx);\n        doc.write(`const ${outputVar} = ${helperConst}(${accessor});`);\n        doc.write(`if (${outputVar} === INVALID) return INVALID;`);\n        return outputVar;\n    }\n    return accessor;\n}")
                                                            _stmt_stack[-1].append(value_1902)
                                                            value_1903 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1903)
                                                            value_1904 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1904)
                                                            def value_1905():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1905()
                                                                return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_586256fd78), (state, ))
                                                            value_1906 = _roots.keep(value_1905())
                                                            value_1907 = _Cell(value_1906)
                                                            _stmt_stack[-1].append(value_1907)
                                                            value_1908 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1899, value_1900, value_1901, value_1902, value_1903, value_1904, value_1907)
                                                            _stmt_stack[-1].append(value_1908)
                                                            value_1909 = _Cell(value_1908)
                                                            _stmt_stack[-1].append(value_1909)
                                                            value_1910 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1910)
                                                            value_1911 = _Cell(value_1910)
                                                            _stmt_stack[-1].append(value_1911)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1912 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1913 = _Cell(value_1912)
                                                                    value_1914 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1915 = _Cell(value_1914)
                                                                    value_1916 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1917 = _Cell(value_1916)
                                                                    value_1918 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1919 = _Cell(value_1918)
                                                                    value_1920 = _Vector([value_1913, value_1915, value_1917, value_1919], 4)
                                                                    local_t2p_l885_4a798794b6_1920 = _roots.bind(_Cell(value_1920))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1922 = _roots.keep(local_t2p_l885_4a798794b6_1920)
                                                                value_1923 = value_1922
                                                            value_1924 = _Cell(value_1923)
                                                            _stmt_stack[-1].append(value_1924)
                                                            value_1925 = _Cell("generateTransformCheck")
                                                            _stmt_stack[-1].append(value_1925)
                                                            value_1926 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1926)
                                                            value_1927 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1909, value_1911, value_1924, value_1925, value_1926)
                                                            _stmt_stack[-1].append(value_1927)
                                                            local_t2p_l886_1e2d09f06c_1927 = value_1927
                                                            _roots.scopes[-1].append(local_t2p_l886_1e2d09f06c_1927)
                                                        with _roots.heap.statement_context:
                                                            value_1929 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1929)
                                                            value_1930 = _Cell(value_1929)
                                                            _stmt_stack[-1].append(value_1930)
                                                            value_1931 = local_t2p_l886_1e2d09f06c_1927
                                                            value_1932 = _Cell(value_1931)
                                                            _stmt_stack[-1].append(value_1932)
                                                            value_1933 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1930, value_1932)
                                                        value_1934 = local_t2p_l886_1e2d09f06c_1927
                                                        value_1935 = value_1934
                                                    value_1936 = _roots.keep(value_1935)
                                            _stmt_stack.append([])
                                            try:
                                                value_1937 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1937)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1937, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1898()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1938 = local_t2p_l809_89e6ac0d34_143
                                    value_1939 = value_1938 <= 36
                                    if value_1939:
                                        def value_1940():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1941 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:89530")
                                                            _stmt_stack[-1].append(value_1941)
                                                            value_1942 = _Cell("generateCatchCheck")
                                                            _stmt_stack[-1].append(value_1942)
                                                            value_1943 = _Cell(4.0)
                                                            _stmt_stack[-1].append(value_1943)
                                                            value_1944 = _Cell("function generateCatchCheck(doc, ctx, schema, accessor) {\n    const def = schema._zod.def;\n    // An untagged catchValue is a user callback, and one reading `ctx.error` needs the caller's per-parse error map. Catch *succeeds*, so a wrong message there is unobservable — refuse at codegen, and not islandable either, since `runtimeRun` has no context to hand it.\n    if (!def.catchValue[util.CONSTANT_CATCH]) {\n        throw new ZodCompileUnsupportedError(\"catch with a callback (only a constant catch value compiles)\", false);\n    }\n    const outputVar = newVar(ctx);\n    doc.write(`let ${outputVar} = (() => {`);\n    doc.indented((d) => {\n        const innerOut = compileChild(d, ctx, def.innerType, accessor);\n        d.write(`return ${innerOut};`);\n    });\n    doc.write(`})();`);\n    const innerConst = addConstant(ctx, def.innerType);\n    const catchConst = addUserConstant(ctx, def.catchValue);\n    const catchHelperConst = addConstant(ctx, runtimeCatch);\n    doc.write(`if (${outputVar} === INVALID) {`);\n    doc.indented((d) => {\n        d.write(`${outputVar} = ${catchHelperConst}(${innerConst}, ${catchConst}, ${accessor});`);\n        d.write(`if (${outputVar} === INVALID) return INVALID;`);\n    });\n    doc.write(`}`);\n    return outputVar;\n}")
                                                            _stmt_stack[-1].append(value_1944)
                                                            value_1945 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1945)
                                                            value_1946 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1946)
                                                            def value_1947():
                                                                def invoke(argument0, argument1, argument2, argument3):
                                                                    return unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                                                                def clone():
                                                                    return value_1947()
                                                                return _Function(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd, invoke, clone, state._function_code(unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_d6a6f057fd), (state, ))
                                                            value_1948 = _roots.keep(value_1947())
                                                            value_1949 = _Cell(value_1948)
                                                            _stmt_stack[-1].append(value_1949)
                                                            value_1950 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_1941, value_1942, value_1943, value_1944, value_1945, value_1946, value_1949)
                                                            _stmt_stack[-1].append(value_1950)
                                                            value_1951 = _Cell(value_1950)
                                                            _stmt_stack[-1].append(value_1951)
                                                            value_1952 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                            _stmt_stack[-1].append(value_1952)
                                                            value_1953 = _Cell(value_1952)
                                                            _stmt_stack[-1].append(value_1953)
                                                            with _roots.heap.scope_context:
                                                                try:
                                                                    value_1954 = local_t2p_l794_27b0d47a26_3.get()
                                                                    value_1955 = _Cell(value_1954)
                                                                    value_1956 = local_t2p_l795_04ea3e215e_4.get()
                                                                    value_1957 = _Cell(value_1956)
                                                                    value_1958 = local_t2p_l796_5bc983b448_5.get()
                                                                    value_1959 = _Cell(value_1958)
                                                                    value_1960 = local_t2p_l797_4bfa0013d6_6.get()
                                                                    value_1961 = _Cell(value_1960)
                                                                    value_1962 = _Vector([value_1955, value_1957, value_1959, value_1961], 4)
                                                                    local_t2p_l887_cde8f3ad78_1962 = _roots.bind(_Cell(value_1962))
                                                                finally:
                                                                    if _stmt_heap.tables:
                                                                        _stmt_heap.work += 1
                                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                                            _stmt_heap.collect()
                                                                value_1964 = _roots.keep(local_t2p_l887_cde8f3ad78_1962)
                                                                value_1965 = value_1964
                                                            value_1966 = _Cell(value_1965)
                                                            _stmt_stack[-1].append(value_1966)
                                                            value_1967 = _Cell("generateCatchCheck")
                                                            _stmt_stack[-1].append(value_1967)
                                                            value_1968 = _Cell(True)
                                                            _stmt_stack[-1].append(value_1968)
                                                            value_1969 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_1951, value_1953, value_1966, value_1967, value_1968)
                                                            _stmt_stack[-1].append(value_1969)
                                                            local_t2p_l888_2e85d73c00_1969 = value_1969
                                                            _roots.scopes[-1].append(local_t2p_l888_2e85d73c00_1969)
                                                        with _roots.heap.statement_context:
                                                            value_1971 = local_t2p_l804_35ac0914a3_34.get()
                                                            _stmt_stack[-1].append(value_1971)
                                                            value_1972 = _Cell(value_1971)
                                                            _stmt_stack[-1].append(value_1972)
                                                            value_1973 = local_t2p_l888_2e85d73c00_1969
                                                            value_1974 = _Cell(value_1973)
                                                            _stmt_stack[-1].append(value_1974)
                                                            value_1975 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_1972, value_1974)
                                                        value_1976 = local_t2p_l888_2e85d73c00_1969
                                                        value_1977 = value_1976
                                                    value_1978 = _roots.keep(value_1977)
                                            _stmt_stack.append([])
                                            try:
                                                value_1979 = unit_31073c9e2e5f.Type____npm_cache_packages_e149b34141797f1bdf_11bf950206._empty_0
                                                _stmt_stack[-1].append(value_1979)
                                                raise _Thrown("_exception_c4b5d64af4dd8d", value_1979, True)
                                            except (_Return, _Thrown) as _stmt_error:
                                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                    _stmt_stack[-2].append(_stmt_error.value)
                                                raise
                                            finally:
                                                _stmt_stack.pop()
                                                if _stmt_heap.tables:
                                                    _stmt_heap.work += 1
                                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                                        _stmt_heap.collect()
                                        value_1940()
                                    else:
                                        pass
                                with _roots.heap.statement_context:
                                    value_1980 = local_t2p_l809_89e6ac0d34_143
                                    value_1981 = value_1980 <= 37
                                    if value_1981:
                                        def value_1982():
                                            nonlocal local_t2p_l809_89e6ac0d34_143
                                            with _roots.heap.statement_context:
                                                with _roots.heap.statement_context:
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1983 = local_t2p_l802_ff0ab0d4d6_26.get()
                                                            _stmt_stack[-1].append(value_1983)
                                                            value_1984 = _Cell(value_1983)
                                                            _stmt_stack[-1].append(value_1984)
                                                            value_1985 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1984)
                                                            _stmt_stack[-1].append(value_1985)
                                                        value_1986 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                        _stmt_stack[-1].append(value_1986)
                                                        value_1987 = value_1986
                                                with _roots.heap.statement_context:
                                                    value_1988 = state.global____npm_cache_packages_e149b34141797f1bdf_d13e0cabbb.get()
                                                    _stmt_stack[-1].append(value_1988)
                                                    value_1989 = _Cell(value_1988)
                                                    _stmt_stack[-1].append(value_1989)
                                                    value_1990 = _Cell("ZodCompileUnsupportedError")
                                                    _stmt_stack[-1].append(value_1990)
                                                    value_1991 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_1989, value_1990)
                                                    _stmt_stack[-1].append(value_1991)
                                                    value_1992 = _Cell(value_1991)
                                                    _stmt_stack[-1].append(value_1992)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_1993 = "schema type "
                                                            value_1994 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_1993,))
                                                            _stmt_stack[-1].append(value_1994)
                                                            value_1995 = _Cell(value_1994)
                                                            _stmt_stack[-1].append(value_1995)
                                                            value_1996 = local_t2p_l802_ff0ab0d4d6_26.get()
                                                            _stmt_stack[-1].append(value_1996)
                                                            value_1997 = _Cell(value_1996)
                                                            _stmt_stack[-1].append(value_1997)
                                                            value_1998 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_1997)
                                                            _stmt_stack[-1].append(value_1998)
                                                            value_1999 = _Cell(value_1998)
                                                            _stmt_stack[-1].append(value_1999)
                                                            value_2000 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_1999)
                                                            _stmt_stack[-1].append(value_2000)
                                                            value_2001 = _Cell(value_2000)
                                                            _stmt_stack[-1].append(value_2001)
                                                            value_2002 = ""
                                                            value_2003 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_2002,))
                                                            _stmt_stack[-1].append(value_2003)
                                                            value_2004 = _Cell(value_2003)
                                                            _stmt_stack[-1].append(value_2004)
                                                            value_2005 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_2001, value_2004)
                                                            _stmt_stack[-1].append(value_2005)
                                                            value_2006 = _Cell(value_2005)
                                                            _stmt_stack[-1].append(value_2006)
                                                            value_2007 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_1995, value_2006)
                                                            _stmt_stack[-1].append(value_2007)
                                                            value_2008 = _Cell(value_2007)
                                                            _stmt_stack[-1].append(value_2008)
                                                            value_2009 = _roots.keep(_Vector([value_2008], 1))
                                                            local_t2p_l889_49782b2e23_2009 = _roots.bind(_Cell(value_2009))
                                                        value_2011 = _roots.keep(local_t2p_l889_49782b2e23_2009)
                                                        value_2012 = value_2011
                                                    value_2013 = _Cell(value_2012)
                                                    _stmt_stack[-1].append(value_2013)
                                                    value_2014 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsConstruct_93031____6c343b9dd2(state, value_1992, value_2013)
                                                    _stmt_stack[-1].append(value_2014)
                                                    raise _Thrown("_exception_e18b50ad06c684", value_2014, True)
                                        value_1982()
                                    else:
                                        pass
                            except _Thrown as value_146:
                                if value_146.type_key == "_exception_c4b5d64af4dd8d":
                                    with _roots.heap.scope_context:
                                        local_t2p_l890_81eec5714b_2014 = _roots.bind(_Cell(value_146.value))
                                else:
                                    raise
                        except BaseException as value_146:
                            value_145 = value_146
                        if not isinstance(value_145, (_Exit, _Abort)):
                            try:
                                with _Unwinding(state, value_145):
                                    pass
                            except BaseException as value_146:
                                value_145 = value_146
                        if value_145 is not None:
                            raise value_145
            _stmt_stack.append([])
            try:
                value_2016 = local_t2p_l804_35ac0914a3_34.get()
                _stmt_stack[-1].append(value_2016)
                value_2017 = _Cell(value_2016)
                _stmt_stack[-1].append(value_2017)
                value_2018 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2017)
                _stmt_stack[-1].append(value_2018)
                value_2019 = _Cell(value_2018)
                _stmt_stack[-1].append(value_2019)
                value_2020 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                _stmt_stack[-1].append(value_2020)
                value_2021 = _Cell(value_2020)
                _stmt_stack[-1].append(value_2021)
                value_2022 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_2019, value_2021)
                value_2023 = value_2022
                value_2024 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_2023,))
                _stmt_stack[-1].append(value_2024)
                value_2025 = _Cell(value_2024)
                _stmt_stack[-1].append(value_2025)
                value_2026 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_2025)
                if value_2026:
                    _stmt_stack.append([])
                    try:
                        value_2027 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_1
                        _stmt_stack[-1].append(value_2027)
                        raise _Return(value_2027)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_2028 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:13030")
                _stmt_stack[-1].append(value_2028)
                value_2029 = _Cell("generateChecks")
                _stmt_stack[-1].append(value_2029)
                value_2030 = _Cell(4.0)
                _stmt_stack[-1].append(value_2030)
                value_2031 = _Cell("function generateChecks(doc, ctx, schema, accessor) {\n    const schemaChecks = schema._zod.def.checks;\n    if (!schemaChecks || schemaChecks.length === 0)\n        return accessor;\n    // Track current accessor - may change if overwrite checks are encountered\n    let currentAccessor = accessor;\n    for (const check of schemaChecks) {\n        const def = check._zod.def;\n        // A custom `when` skips a check the fast path always runs; the one auto-defaulted on size/length classes matches its bail-on-first-failure.\n        if (def.when && !WHEN_DEFAULTED_CHECKS.has(def.check)) {\n            throw new ZodCompileUnsupportedError(`check with a custom \"when\" condition`);\n        }\n        switch (def.check) {\n            case \"greater_than\":\n                generateGreaterThanCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"less_than\":\n                generateLessThanCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"multiple_of\":\n                generateMultipleOfCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"number_format\":\n                generateNumberFormatCheck(doc, def, currentAccessor);\n                break;\n            case \"min_length\": {\n                const min = numericOperand(def.minimum, \"min_length\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length >= ${min} && ${currentAccessor}.length < ${def.minimum * 2}`);\n                doc.write(`if (${len} < ${min}) return INVALID;`);\n                break;\n            }\n            case \"max_length\": {\n                const max = numericOperand(def.maximum, \"max_length\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length > ${max}`);\n                doc.write(`if (${len} > ${max}) return INVALID;`);\n                break;\n            }\n            case \"length_equals\": {\n                const exact = numericOperand(def.length, \"length_equals\");\n                const len = codePointLengthVar(doc, ctx, currentAccessor, `${currentAccessor}.length >= ${exact} && ${currentAccessor}.length <= ${def.length * 2}`);\n                doc.write(`if (${len} !== ${exact}) return INVALID;`);\n                break;\n            }\n            case \"min_size\":\n                doc.write(`if (${currentAccessor}.size < ${numericOperand(def.minimum, \"min_size\")}) return INVALID;`);\n                break;\n            case \"max_size\":\n                doc.write(`if (${currentAccessor}.size > ${numericOperand(def.maximum, \"max_size\")}) return INVALID;`);\n                break;\n            case \"size_equals\":\n                doc.write(`if (${currentAccessor}.size !== ${numericOperand(def.size, \"size_equals\")}) return INVALID;`);\n                break;\n            case \"string_format\":\n                currentAccessor = generateStringFormatCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"custom\":\n                currentAccessor = generateCustomRefineCheck(doc, ctx, check, currentAccessor);\n                break;\n            case \"bigint_format\":\n                generateBigIntFormatCheck(doc, def, currentAccessor);\n                break;\n            case \"mime_type\":\n                generateMimeTypeCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"property\":\n                generatePropertyCheck(doc, ctx, def, currentAccessor);\n                break;\n            case \"properties\":\n                generatePropertiesChecks(doc, ctx, def, currentAccessor);\n                break;\n            case \"overwrite\": {\n                // Overwrite transforms the value - create new variable for transformed result\n                const newAccessor = newVar(ctx);\n                generateOverwriteCheck(doc, ctx, check, currentAccessor, newAccessor);\n                currentAccessor = newAccessor;\n                break;\n            }\n            default: {\n                void def;\n                throw new ZodCompileUnsupportedError(`check type ${def.check}`);\n            }\n        }\n    }\n    return currentAccessor;\n}")
                _stmt_stack[-1].append(value_2031)
                value_2032 = _Cell(True)
                _stmt_stack[-1].append(value_2032)
                value_2033 = _Cell(True)
                _stmt_stack[-1].append(value_2033)
                def value_2034():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_2034()
                    return _Function(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388, invoke, clone, state._function_code(unit_ffbe78d6f837.fn____npm_cache_packages_e149b34141797f1bdf_3fe36cf388), (state, ))
                value_2035 = _roots.keep(value_2034())
                value_2036 = _Cell(value_2035)
                _stmt_stack[-1].append(value_2036)
                value_2037 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsModuleSourceCallable_70_a11e3bfdc4(state, value_2028, value_2029, value_2030, value_2031, value_2032, value_2033, value_2036)
                _stmt_stack[-1].append(value_2037)
                value_2038 = _Cell(value_2037)
                _stmt_stack[-1].append(value_2038)
                value_2039 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2039)
                value_2040 = _Cell(value_2039)
                _stmt_stack[-1].append(value_2040)
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_2041 = local_t2p_l794_27b0d47a26_3.get()
                        _stmt_stack[-1].append(value_2041)
                        value_2042 = _Cell(value_2041)
                        _stmt_stack[-1].append(value_2042)
                        value_2043 = local_t2p_l795_04ea3e215e_4.get()
                        _stmt_stack[-1].append(value_2043)
                        value_2044 = _Cell(value_2043)
                        _stmt_stack[-1].append(value_2044)
                        value_2045 = local_t2p_l796_5bc983b448_5.get()
                        _stmt_stack[-1].append(value_2045)
                        value_2046 = _Cell(value_2045)
                        _stmt_stack[-1].append(value_2046)
                        value_2047 = local_t2p_l804_35ac0914a3_34.get()
                        _stmt_stack[-1].append(value_2047)
                        value_2048 = _Cell(value_2047)
                        _stmt_stack[-1].append(value_2048)
                        value_2049 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_2048)
                        _stmt_stack[-1].append(value_2049)
                        value_2050 = _Cell(value_2049)
                        _stmt_stack[-1].append(value_2050)
                        value_2051 = _roots.keep(_Vector([value_2042, value_2044, value_2046, value_2050], 4))
                        local_t2p_l891_d1382abcb2_2051 = _roots.bind(_Cell(value_2051))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_2053 = _roots.keep(local_t2p_l891_d1382abcb2_2051)
                    value_2054 = value_2053
                value_2055 = _Cell(value_2054)
                _stmt_stack[-1].append(value_2055)
                value_2056 = _Cell("generateChecks")
                _stmt_stack[-1].append(value_2056)
                value_2057 = _Cell(True)
                _stmt_stack[-1].append(value_2057)
                value_2058 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_2038, value_2040, value_2055, value_2056, value_2057)
                _stmt_stack[-1].append(value_2058)
                raise _Return(value_2058)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_2059 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _stmt_stack[-1].append(value_2059)
                raise _Return(value_2059)
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee = False
def fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee(state, local_t2p_l2454_9eb3b13c12_0, local_t2p_l2455_fb9c441385_1, local_t2p_l2456_4cc45a7726_2, local_t2p_l2457_9f6f6f6ea3_3, local_t2p_l2458_3038aeeae7_4, local_t2p_l2459_fbdadc2596_5):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee, unit_67ea2f6cc884, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3b985261ee = True
    with state._heap.frame(state, (local_t2p_l2454_9eb3b13c12_0, local_t2p_l2455_fb9c441385_1, local_t2p_l2456_4cc45a7726_2, local_t2p_l2457_9f6f6f6ea3_3, local_t2p_l2458_3038aeeae7_4, local_t2p_l2459_fbdadc2596_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l2454_9eb3b13c12_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2455_fb9c441385_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2459_fbdadc2596_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l2456_4cc45a7726_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l2457_9f6f6f6ea3_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l2459_fbdadc2596_5.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(0.0)
                _stmt_stack[-1].append(value_19)
                value_20 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_18, value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(value_20)
                _stmt_stack[-1].append(value_21)
                value_22 = local_t2p_l2459_fbdadc2596_5.get()
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = _Cell(1.0)
                _stmt_stack[-1].append(value_24)
                value_25 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_23, value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(value_25)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_e248500872(state, value_8, value_10, value_12, value_14, value_16, value_21, value_26)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310 = False
def fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310(state, local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310, unit_67ea2f6cc884, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_74d48eb310 = True
    with state._heap.frame(state, (local_t2p_l2560_5c25be2b10_0, local_t2p_l2561_a57989ca00_1, local_t2p_l2562_38437dc815_2, local_t2p_l2563_945700f8cb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2561_a57989ca00_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2563_945700f8cb_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2560_5c25be2b10_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2563_945700f8cb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2563_945700f8cb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_8d154d09f7(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b = False
def fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b(state, local_t2p_l2564_b16b5e73f4_0, local_t2p_l2565_90f0dea003_1, local_t2p_l2566_a0bd36453a_2, local_t2p_l2567_2b1d7feea3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_6d18ae090b = True
    with state._heap.frame(state, (local_t2p_l2564_b16b5e73f4_0, local_t2p_l2565_90f0dea003_1, local_t2p_l2566_a0bd36453a_2, local_t2p_l2567_2b1d7feea3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2565_90f0dea003_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2567_2b1d7feea3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2564_b16b5e73f4_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_a5d39e8631(state, value_6, value_8, value_10)
                _stmt_stack[-1].append(value_11)
                _roots.operands[0].append(value_11)
                return value_11
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18(state, local_t2p_l2636_043cf7a3dc_0, local_t2p_l2637_e1b25702c3_1, local_t2p_l2638_aeecc47dc1_2, local_t2p_l2639_5ac30c922b_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3e2d5c0d18 = True
    with state._heap.frame(state, (local_t2p_l2636_043cf7a3dc_0, local_t2p_l2637_e1b25702c3_1, local_t2p_l2638_aeecc47dc1_2, local_t2p_l2639_5ac30c922b_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2637_e1b25702c3_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2639_5ac30c922b_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2636_043cf7a3dc_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2639_5ac30c922b_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2639_5ac30c922b_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2639_5ac30c922b_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2639_5ac30c922b_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_d00d9d65a7(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600 = False
def fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600(state, local_t2p_l2648_5156f2e91c_0, local_t2p_l2649_3240fbff18_1, local_t2p_l2650_281953fed8_2, local_t2p_l2651_f2b469e316_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600, unit_71e806ae5b9b, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_4 as unit_71e806ae5b9b
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_e6f56cb600 = True
    with state._heap.frame(state, (local_t2p_l2648_5156f2e91c_0, local_t2p_l2649_3240fbff18_1, local_t2p_l2650_281953fed8_2, local_t2p_l2651_f2b469e316_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l2649_3240fbff18_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l2651_f2b469e316_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l2648_5156f2e91c_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l2651_f2b469e316_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l2651_f2b469e316_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l2651_f2b469e316_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = local_t2p_l2651_f2b469e316_3.get()
                _stmt_stack[-1].append(value_26)
                value_27 = _Cell(value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(3.0)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_27, value_28)
                _stmt_stack[-1].append(value_29)
                value_30 = _Cell(value_29)
                _stmt_stack[-1].append(value_30)
                value_31 = unit_71e806ae5b9b.fn____npm_cache_packages_e149b34141797f1bdf_868dba25d9(state, value_6, value_8, value_10, value_15, value_20, value_25, value_30)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da = False
def fn____npm_cache_packages_e149b34141797f1bdf_04203510da(state, local_t2p_l2735_c034ba3038_0, local_t2p_l2736_cb9a03fa13_1, local_t2p_l2737_844783ef6a_2, local_t2p_l2738_8852c151a6_3, local_t2p_l2739_4a749b00f8_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_04203510da"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da, unit_232313f05355, unit_27fa1200fdb8, unit_5f1acd6a945c, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core import util_ddfb7f8cc2 as unit_27fa1200fdb8
        from pcc_js.runtime.units.runtime_source import module_exports_bf3d6de1a5 as unit_5f1acd6a945c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_04203510da = True
    with state._heap.frame(state, (local_t2p_l2735_c034ba3038_0, local_t2p_l2736_cb9a03fa13_1, local_t2p_l2737_844783ef6a_2, local_t2p_l2738_8852c151a6_3, local_t2p_l2739_4a749b00f8_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2739_4a749b00f8_4.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsTypeof_132606____0bac68399c(state, value_7)
                value_9 = value_8
                value_10 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_9,))
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = "symbol"
                value_13 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_12,))
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = unit_232313f05355.fn_t2p_rt_core_ts_jsStrictEqual_117061____1e7d8e9286(state, value_11, value_14)
                value_16 = value_15
                value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_16,))
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_18)
                if value_19:
                    value_21 = "["
                    value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                    _stmt_stack[-1].append(value_22)
                    value_23 = _Cell(value_22)
                    _stmt_stack[-1].append(value_23)
                    value_24 = local_t2p_l2735_c034ba3038_0.get()
                    _stmt_stack[-1].append(value_24)
                    value_25 = _Cell(value_24)
                    _stmt_stack[-1].append(value_25)
                    value_26 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = _Cell(value_26)
                    _stmt_stack[-1].append(value_27)
                    value_28 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                    _stmt_stack[-1].append(value_28)
                    value_29 = _Cell(value_28)
                    _stmt_stack[-1].append(value_29)
                    with _roots.heap.scope_context:
                        try:
                            value_30 = local_t2p_l2739_4a749b00f8_4.get()
                            value_31 = _Cell(value_30)
                            value_32 = _Vector([value_31], 1)
                            local_t2p_l2740_876a097b68_32 = _roots.bind(_Cell(value_32))
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_34 = _roots.keep(local_t2p_l2740_876a097b68_32)
                        value_35 = value_34
                    value_36 = _Cell(value_35)
                    _stmt_stack[-1].append(value_36)
                    value_37 = _Cell("keyExpr")
                    _stmt_stack[-1].append(value_37)
                    value_38 = _Cell(True)
                    _stmt_stack[-1].append(value_38)
                    value_39 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_36, value_37, value_38)
                    _stmt_stack[-1].append(value_39)
                    value_40 = _Cell(value_39)
                    _stmt_stack[-1].append(value_40)
                    value_41 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_40)
                    _stmt_stack[-1].append(value_41)
                    value_42 = _Cell(value_41)
                    _stmt_stack[-1].append(value_42)
                    value_43 = "]"
                    value_44 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_43,))
                    _stmt_stack[-1].append(value_44)
                    value_45 = _Cell(value_44)
                    _stmt_stack[-1].append(value_45)
                    value_46 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_42, value_45)
                    _stmt_stack[-1].append(value_46)
                    value_47 = _Cell(value_46)
                    _stmt_stack[-1].append(value_47)
                    value_48 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_23, value_47)
                    _stmt_stack[-1].append(value_48)
                    value_20 = value_48
                else:
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_49 = state.global____npm_cache_packages_e149b34141797f1bdf_c2a4b062bd.get()
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_5f1acd6a945c.fn_t2p_rt_module_exports_ts_jsModuleGetName_7e1a8f3bbb(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            local_t2p_l2741_3ccf936f28_51 = value_51
                            _roots.scopes[-1].append(local_t2p_l2741_3ccf936f28_51)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_53 = local_t2p_l2741_3ccf936f28_51
                            value_54 = _Cell(value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = "esc"
                            value_56 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_55,))
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_54, value_57)
                            _stmt_stack[-1].append(value_58)
                            local_t2p_l2742_38df97f94f_58 = value_58
                            _roots.scopes[-1].append(local_t2p_l2742_38df97f94f_58)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_60 = local_t2p_l2741_3ccf936f28_51
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = local_t2p_l2742_38df97f94f_58
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_61, value_63)
                            _stmt_stack[-1].append(value_64)
                            local_t2p_l2743_d8c6c99868_64 = value_64
                            _roots.scopes[-1].append(local_t2p_l2743_d8c6c99868_64)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_66 = local_t2p_l2743_d8c6c99868_64
                        value_67 = _Cell(value_66)
                        _stmt_stack[-1].append(value_67)
                        value_68 = local_t2p_l2741_3ccf936f28_51
                        value_69 = _Cell(value_68)
                        _stmt_stack[-1].append(value_69)
                        value_70 = local_t2p_l2742_38df97f94f_58
                        value_71 = _Cell(value_70)
                        _stmt_stack[-1].append(value_71)
                        with _roots.heap.scope_context:
                            try:
                                value_72 = local_t2p_l2739_4a749b00f8_4.get()
                                value_73 = _Cell(value_72)
                                value_74 = _Vector([value_73], 1)
                                local_t2p_l2744_9172d369a0_74 = _roots.bind(_Cell(value_74))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_76 = _roots.keep(local_t2p_l2744_9172d369a0_74)
                            value_77 = value_76
                        value_78 = _Cell(value_77)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_67, value_69, value_71, value_78)
                        _stmt_stack[-1].append(value_79)
                        value_80 = value_79
                    value_20 = value_80
                _roots.operands[0].append(value_20)
                return value_20
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34 = False
def fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34(state, local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_8c8890bd34 = True
    with state._heap.frame(state, (local_t2p_l2745_c3a590ed24_0, local_t2p_l2746_7441c9b066_1, local_t2p_l2747_90802e0a88_2, local_t2p_l2748_e8f13c4662_3, local_t2p_l2749_60afa86d19_4,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_6 = local_t2p_l2745_c3a590ed24_0.get()
                _stmt_stack[-1].append(value_6)
                value_7 = _Cell(value_6)
                _stmt_stack[-1].append(value_7)
                value_8 = local_t2p_l2749_60afa86d19_4.get()
                _stmt_stack[-1].append(value_8)
                value_9 = _Cell(value_8)
                _stmt_stack[-1].append(value_9)
                value_10 = local_t2p_l2746_7441c9b066_1.get()
                _stmt_stack[-1].append(value_10)
                value_11 = _Cell(value_10)
                _stmt_stack[-1].append(value_11)
                value_12 = local_t2p_l2747_90802e0a88_2.get()
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(value_12)
                _stmt_stack[-1].append(value_13)
                value_14 = local_t2p_l2749_60afa86d19_4.get()
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(0.0)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_15, value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = fn____npm_cache_packages_e149b34141797f1bdf_04203510da(state, value_7, value_9, value_11, value_13, value_18)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74 = False
def fn____npm_cache_packages_e149b34141797f1bdf_142463df74(state, local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_142463df74"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74, unit_3096248fcb8f, unit_c5fed1039dd5
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74:
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_5 as unit_3096248fcb8f
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_142463df74 = True
    with state._heap.frame(state, (local_t2p_l3073_c6859974d5_0, local_t2p_l3074_088d5522ce_1, local_t2p_l3075_6087d86eba_2, local_t2p_l3076_2d7ffab9e3_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3074_088d5522ce_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3076_2d7ffab9e3_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3073_c6859974d5_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3076_2d7ffab9e3_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3076_2d7ffab9e3_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l3076_2d7ffab9e3_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_3096248fcb8f.fn____npm_cache_packages_e149b34141797f1bdf_cec20be3a3(state, value_6, value_8, value_10, value_15, value_20, value_25)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784 = False
def fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784(state, local_t2p_l3137_373920fb86_0, local_t2p_l3138_40c572acc3_1, local_t2p_l3139_1c128a7f5b_2, local_t2p_l3140_e1b1d42ad3_3, local_t2p_l3141_d6bdd36336_4, local_t2p_l3142_26e6b42e41_5, local_t2p_l3143_0c6658a7c8_6, local_t2p_l3144_61af49c519_7, local_t2p_l3145_8fe8ab4370_8, local_t2p_l3146_dd96ffb509_9):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784, unit_232313f05355, unit_67ea2f6cc884, unit_8bbb157562b1, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_ac73ed8aef22, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871, unit_fa6768f26563
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_2 as unit_67ea2f6cc884
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_1e88d89784 = True
    with state._heap.frame(state, (local_t2p_l3137_373920fb86_0, local_t2p_l3138_40c572acc3_1, local_t2p_l3139_1c128a7f5b_2, local_t2p_l3140_e1b1d42ad3_3, local_t2p_l3141_d6bdd36336_4, local_t2p_l3142_26e6b42e41_5, local_t2p_l3143_0c6658a7c8_6, local_t2p_l3144_61af49c519_7, local_t2p_l3145_8fe8ab4370_8, local_t2p_l3146_dd96ffb509_9,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_11 = _Cell("innerOutput")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l3147_4b245c88ca_13 = value_13
                _roots.scopes[-1].append(local_t2p_l3147_4b245c88ca_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = local_t2p_l3147_4b245c88ca_13
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell("___npm_cache_packages_e149b34141797f1bdf7181e56e30667a353ec3e85b0e7585c78692f24071ee73c11dc3b64aa3dba401bcb276dd83e5ec7b8a5179f47df2182316020c088fd484_package_v4_core_compile_js:34243")
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_18)
                value_19 = _Cell(4.0)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell("function generateCheck(doc, ctx, schema, accessor, needsValue = true) {\n    const def = schema._zod.def;\n    const type = def.type;\n    // A coercing schema would compile to the bare type test and reject what it should convert; inside a union that reads as a rejected branch, so refuse at codegen.\n    if (def.coerce) {\n        throw new ZodCompileUnsupportedError(`coercion (z.coerce.${type}())`);\n    }\n    // A node builds its output when its caller reads one, or when it carries checks of its own, since a check reads what was built. One polarity for the whole walk: this is what the node does, and it is what its children are told they need.\n    const buildsValue = needsValue || !!def.checks?.length;\n    let typeAccessor;\n    switch (type) {\n        case \"string\":\n            typeAccessor = generateStringCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"number\":\n            typeAccessor = generateNumberCheck(doc, schema, accessor);\n            break;\n        case \"boolean\":\n            typeAccessor = generateBooleanCheck(doc, accessor);\n            break;\n        case \"bigint\":\n            typeAccessor = generateBigIntCheck(doc, schema, accessor);\n            break;\n        case \"symbol\":\n            typeAccessor = generateSymbolCheck(doc, accessor);\n            break;\n        case \"undefined\":\n            typeAccessor = generateUndefinedCheck(doc, accessor);\n            break;\n        case \"null\":\n            typeAccessor = generateNullCheck(doc, accessor);\n            break;\n        case \"any\":\n        case \"unknown\":\n            // No check needed - pass through\n            typeAccessor = accessor;\n            break;\n        case \"never\":\n            doc.write(\"return INVALID;\");\n            typeAccessor = accessor;\n            break;\n        case \"void\":\n            typeAccessor = generateVoidCheck(doc, accessor);\n            break;\n        case \"nan\":\n            typeAccessor = generateNaNCheck(doc, accessor);\n            break;\n        case \"date\":\n            typeAccessor = generateDateCheck(doc, accessor);\n            break;\n        case \"object\":\n            typeAccessor = generateObjectCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"optional\":\n            typeAccessor = generateOptionalCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"nullable\":\n            typeAccessor = generateNullableCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"array\":\n            typeAccessor = generateArrayCheck(doc, ctx, schema, accessor, buildsValue);\n            break;\n        case \"literal\":\n            typeAccessor = generateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"enum\":\n            typeAccessor = generateEnumCheck(doc, ctx, schema, accessor);\n            break;\n        case \"readonly\": {\n            const innerOut = generateWrapperCheck(doc, ctx, schema, accessor);\n            // Runtime freezes the parsed value (schemas.ts handleReadonlyResult).\n            const frozenVar = newVar(ctx);\n            doc.write(`const ${frozenVar} = Object.freeze(${innerOut});`);\n            typeAccessor = frozenVar;\n            break;\n        }\n        case \"success\":\n            // Runtime output is `issues.length === 0`. The fast path only reaches\n            // here when the inner check passed (failure returns INVALID and the\n            // runtime fallback reproduces the inner issues), so the output is\n            // always `true`.\n            generateWrapperCheck(doc, ctx, schema, accessor);\n            typeAccessor = \"true\";\n            break;\n        case \"default\":\n        case \"prefault\":\n            typeAccessor = generateDefaultCheck(doc, ctx, schema, accessor);\n            break;\n        case \"nonoptional\":\n            typeAccessor = generateNonOptionalCheck(doc, ctx, schema, accessor);\n            break;\n        case \"tuple\":\n            typeAccessor = generateTupleCheck(doc, ctx, schema, accessor);\n            break;\n        case \"union\":\n            typeAccessor = generateUnionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"intersection\":\n            typeAccessor = generateIntersectionCheck(doc, ctx, schema, accessor);\n            break;\n        case \"record\":\n            typeAccessor = generateRecordCheck(doc, ctx, schema, accessor);\n            break;\n        case \"map\":\n            typeAccessor = generateMapCheck(doc, ctx, schema, accessor);\n            break;\n        case \"set\":\n            typeAccessor = generateSetCheck(doc, ctx, schema, accessor);\n            break;\n        case \"file\":\n            typeAccessor = generateFileCheck(doc, accessor);\n            break;\n        case \"template_literal\":\n            typeAccessor = generateTemplateLiteralCheck(doc, ctx, schema, accessor);\n            break;\n        case \"lazy\":\n            typeAccessor = generateLazyCheck(doc, ctx, schema, accessor);\n            break;\n        case \"pipe\":\n            typeAccessor = generatePipeCheck(doc, ctx, schema, accessor);\n            break;\n        case \"custom\":\n            typeAccessor = generateCustomCheck(doc, ctx, schema, accessor);\n            break;\n        case \"transform\":\n            typeAccessor = generateTransformCheck(doc, ctx, schema, accessor);\n            break;\n        case \"catch\":\n            typeAccessor = generateCatchCheck(doc, ctx, schema, accessor);\n            break;\n        default: {\n            void type;\n            throw new ZodCompileUnsupportedError(`schema type ${type}`);\n        }\n    }\n    // a node that built nothing has no checks to run: not building requires an empty check list\n    if (typeAccessor === null)\n        return null;\n    // Generate checks after the type-specific validation (may transform value)\n    return generateChecks(doc, ctx, schema, typeAccessor);\n}")
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(True)
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(True)
                _stmt_stack[-1].append(value_22)
                def value_23():
                    def invoke(argument0, argument1, argument2, argument3):
                        return unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d(state, _Cell(argument0), _Cell(argument1), _Cell(argument2), _Cell(argument3))
                    def clone():
                        return value_23()
                    return _Function(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d, invoke, clone, state._function_code(unit_67ea2f6cc884.fn____npm_cache_packages_e149b34141797f1bdf_efefb7567d), (state, ))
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
                        value_30 = local_t2p_l3146_dd96ffb509_9.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = local_t2p_l3137_373920fb86_0.get()
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = local_t2p_l3139_1c128a7f5b_2.get()
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        value_36 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_35)
                        _stmt_stack[-1].append(value_36)
                        value_37 = _Cell(value_36)
                        _stmt_stack[-1].append(value_37)
                        value_38 = _Cell("innerType")
                        _stmt_stack[-1].append(value_38)
                        value_39 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_37, value_38)
                        _stmt_stack[-1].append(value_39)
                        value_40 = _Cell(value_39)
                        _stmt_stack[-1].append(value_40)
                        value_41 = local_t2p_l3138_40c572acc3_1.get()
                        _stmt_stack[-1].append(value_41)
                        value_42 = _Cell(value_41)
                        _stmt_stack[-1].append(value_42)
                        value_43 = _roots.keep(_Vector([value_31, value_33, value_40, value_42], 4))
                        local_t2p_l3148_6f6045b7e7_43 = _roots.bind(_Cell(value_43))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_45 = _roots.keep(local_t2p_l3148_6f6045b7e7_43)
                    value_46 = value_45
                value_47 = _Cell(value_46)
                _stmt_stack[-1].append(value_47)
                value_48 = _Cell("generateCheck")
                _stmt_stack[-1].append(value_48)
                value_49 = _Cell(True)
                _stmt_stack[-1].append(value_49)
                value_50 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_27, value_29, value_47, value_48, value_49)
                _stmt_stack[-1].append(value_50)
                value_51 = _Cell(value_50)
                _stmt_stack[-1].append(value_51)
                value_52 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_16, value_51)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_53 = local_t2p_l3146_dd96ffb509_9.get()
                        local_t2p_l3149_b822c2e052_53 = value_53
                        _roots.scopes[-1].append(local_t2p_l3149_b822c2e052_53)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_55 = local_t2p_l3149_b822c2e052_53
                        value_56 = _Cell(value_55)
                        _stmt_stack[-1].append(value_56)
                        value_57 = "write"
                        value_58 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_57,))
                        _stmt_stack[-1].append(value_58)
                        value_59 = _Cell(value_58)
                        _stmt_stack[-1].append(value_59)
                        value_60 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_56, value_59)
                        _stmt_stack[-1].append(value_60)
                        local_t2p_l3150_e6c8b2b259_60 = value_60
                        _roots.scopes[-1].append(local_t2p_l3150_e6c8b2b259_60)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_62 = local_t2p_l3149_b822c2e052_53
                        value_63 = _Cell(value_62)
                        _stmt_stack[-1].append(value_63)
                        value_64 = local_t2p_l3150_e6c8b2b259_60
                        value_65 = _Cell(value_64)
                        _stmt_stack[-1].append(value_65)
                        value_66 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_63, value_65)
                        _stmt_stack[-1].append(value_66)
                        local_t2p_l3151_dfbaa1d4ad_66 = value_66
                        _roots.scopes[-1].append(local_t2p_l3151_dfbaa1d4ad_66)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_68 = local_t2p_l3151_dfbaa1d4ad_66
                    value_69 = _Cell(value_68)
                    _stmt_stack[-1].append(value_69)
                    value_70 = local_t2p_l3149_b822c2e052_53
                    value_71 = _Cell(value_70)
                    _stmt_stack[-1].append(value_71)
                    value_72 = local_t2p_l3150_e6c8b2b259_60
                    value_73 = _Cell(value_72)
                    _stmt_stack[-1].append(value_73)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_74 = ""
                            value_75 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_74,))
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = local_t2p_l3140_e1b1d42ad3_3.get()
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_78)
                            _stmt_stack[-1].append(value_79)
                            value_80 = _Cell(value_79)
                            _stmt_stack[-1].append(value_80)
                            value_81 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = _Cell(value_81)
                            _stmt_stack[-1].append(value_82)
                            value_83 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_76, value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = _Cell(value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = " = "
                            value_86 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_85,))
                            _stmt_stack[-1].append(value_86)
                            value_87 = _Cell(value_86)
                            _stmt_stack[-1].append(value_87)
                            value_88 = local_t2p_l3147_4b245c88ca_13
                            value_89 = _Cell(value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = _Cell(value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = _Cell(value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = " === undefined ? "
                            value_95 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_94,))
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_93, value_96)
                            _stmt_stack[-1].append(value_97)
                            value_98 = _Cell(value_97)
                            _stmt_stack[-1].append(value_98)
                            value_99 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_87, value_98)
                            _stmt_stack[-1].append(value_99)
                            value_100 = _Cell(value_99)
                            _stmt_stack[-1].append(value_100)
                            value_101 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_84, value_100)
                            _stmt_stack[-1].append(value_101)
                            value_102 = _Cell(value_101)
                            _stmt_stack[-1].append(value_102)
                            value_103 = local_t2p_l3142_26e6b42e41_5.get()
                            _stmt_stack[-1].append(value_103)
                            value_104 = _Cell(value_103)
                            _stmt_stack[-1].append(value_104)
                            value_105 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = _Cell(value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = "("
                            value_110 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_109,))
                            _stmt_stack[-1].append(value_110)
                            value_111 = _Cell(value_110)
                            _stmt_stack[-1].append(value_111)
                            value_112 = local_t2p_l3141_d6bdd36336_4.get()
                            _stmt_stack[-1].append(value_112)
                            value_113 = _Cell(value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = _Cell(value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = _Cell(value_116)
                            _stmt_stack[-1].append(value_117)
                            value_118 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_111, value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = _Cell(value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_108, value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = _Cell(value_120)
                            _stmt_stack[-1].append(value_121)
                            value_122 = "()) : "
                            value_123 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_122,))
                            _stmt_stack[-1].append(value_123)
                            value_124 = _Cell(value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = local_t2p_l3147_4b245c88ca_13
                            value_126 = _Cell(value_125)
                            _stmt_stack[-1].append(value_126)
                            value_127 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = _Cell(value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = _Cell(value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = ";"
                            value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_131,))
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_130, value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = _Cell(value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_124, value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = _Cell(value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_121, value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _Cell(value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_102, value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _Cell(value_140)
                            _stmt_stack[-1].append(value_141)
                            value_142 = _roots.keep(_Vector([value_141], 1))
                            local_t2p_l3152_f7d00e373d_142 = _roots.bind(_Cell(value_142))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_144 = _roots.keep(local_t2p_l3152_f7d00e373d_142)
                        value_145 = value_144
                    value_146 = _Cell(value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_69, value_71, value_73, value_146)
                    _stmt_stack[-1].append(value_147)
                    value_148 = value_147
            except (_Return, _Thrown) as _stmt_error:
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
                value_149 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_149)
                return value_149
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8(state, local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, local_t2p_l3187_dca8c4f939_2, local_t2p_l3188_4fe2df96cb_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8, unit_c5fed1039dd5, unit_e96060603661
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_npm_zod.units.v4.core.compile_d5b4072fe4.functions import part_8 as unit_e96060603661
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_3cc0930ab8 = True
    with state._heap.frame(state, (local_t2p_l3185_a63379f993_0, local_t2p_l3186_8ceb180a2d_1, local_t2p_l3187_dca8c4f939_2, local_t2p_l3188_4fe2df96cb_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3186_8ceb180a2d_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l3188_4fe2df96cb_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l3185_a63379f993_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l3188_4fe2df96cb_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l3188_4fe2df96cb_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArg_102316____c35f883b5c(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = unit_e96060603661.fn____npm_cache_packages_e149b34141797f1bdf_e03ecda2a7(state, value_6, value_8, value_10, value_15, value_20)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d = False
def fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d(state, local_t2p_l3370_96cb4c03b2_0, local_t2p_l3371_166bbca1dc_1, local_t2p_l3372_531656af22_2, local_t2p_l3373_b24b03fb94_3):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d, unit_ac73ed8aef22
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_8 as unit_ac73ed8aef22
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_cca4cebb4d = True
    with state._heap.frame(state, (local_t2p_l3370_96cb4c03b2_0, local_t2p_l3371_166bbca1dc_1, local_t2p_l3372_531656af22_2, local_t2p_l3373_b24b03fb94_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l3373_b24b03fb94_3.get()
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
                value_13 = _Cell("values")
                _stmt_stack[-1].append(value_13)
                value_14 = unit_ac73ed8aef22.fn_t2p_rt_core_ts_jsGet_39507____0a8e9c1472(state, value_12, value_13)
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

_linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8 = False
def fn____npm_cache_packages_e149b34141797f1bdf_413df212d8(state, local_t2p_l3592_c1b0930991_0, local_t2p_l3593_4711776dfb_1, local_t2p_l3594_412c319140_2, local_t2p_l3595_342de6727a_3, local_t2p_l3596_87c73fa29a_4, local_t2p_l3597_e50f116729_5, local_t2p_l3598_14812506e4_6, local_t2p_l3599_59742fc62b_7, local_t2p_l3600_79c229dcbd_8, local_t2p_l3601_edaa1b7a5f_9, local_t2p_l3602_9795715b15_10):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_413df212d8"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8, unit_232313f05355, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_3 as unit_232313f05355
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_413df212d8 = True
    with state._heap.frame(state, (local_t2p_l3592_c1b0930991_0, local_t2p_l3593_4711776dfb_1, local_t2p_l3594_412c319140_2, local_t2p_l3595_342de6727a_3, local_t2p_l3596_87c73fa29a_4, local_t2p_l3597_e50f116729_5, local_t2p_l3598_14812506e4_6, local_t2p_l3599_59742fc62b_7, local_t2p_l3600_79c229dcbd_8, local_t2p_l3601_edaa1b7a5f_9, local_t2p_l3602_9795715b15_10,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_12 = local_t2p_l3602_9795715b15_10.get()
                        local_t2p_l3603_6881214490_12 = value_12
                        _roots.scopes[-1].append(local_t2p_l3603_6881214490_12)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_14 = local_t2p_l3603_6881214490_12
                        value_15 = _Cell(value_14)
                        _stmt_stack[-1].append(value_15)
                        value_16 = "write"
                        value_17 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_16,))
                        _stmt_stack[-1].append(value_17)
                        value_18 = _Cell(value_17)
                        _stmt_stack[-1].append(value_18)
                        value_19 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_15, value_18)
                        _stmt_stack[-1].append(value_19)
                        local_t2p_l3604_10eed67a87_19 = value_19
                        _roots.scopes[-1].append(local_t2p_l3604_10eed67a87_19)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_21 = local_t2p_l3603_6881214490_12
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = local_t2p_l3604_10eed67a87_19
                        value_24 = _Cell(value_23)
                        _stmt_stack[-1].append(value_24)
                        value_25 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_22, value_24)
                        _stmt_stack[-1].append(value_25)
                        local_t2p_l3605_e887d6a94f_25 = value_25
                        _roots.scopes[-1].append(local_t2p_l3605_e887d6a94f_25)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_27 = local_t2p_l3605_e887d6a94f_25
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l3603_6881214490_12
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    value_31 = local_t2p_l3604_10eed67a87_19
                    value_32 = _Cell(value_31)
                    _stmt_stack[-1].append(value_32)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_33 = "const "
                            value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_33,))
                            _stmt_stack[-1].append(value_34)
                            value_35 = _Cell(value_34)
                            _stmt_stack[-1].append(value_35)
                            value_36 = local_t2p_l3593_4711776dfb_1.get()
                            _stmt_stack[-1].append(value_36)
                            value_37 = _Cell(value_36)
                            _stmt_stack[-1].append(value_37)
                            value_38 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_37)
                            _stmt_stack[-1].append(value_38)
                            value_39 = _Cell(value_38)
                            _stmt_stack[-1].append(value_39)
                            value_40 = " = "
                            value_41 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_40,))
                            _stmt_stack[-1].append(value_41)
                            value_42 = _Cell(value_41)
                            _stmt_stack[-1].append(value_42)
                            value_43 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_39, value_42)
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_35, value_44)
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = local_t2p_l3597_e50f116729_5.get()
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_50)
                            _stmt_stack[-1].append(value_51)
                            value_52 = _Cell(value_51)
                            _stmt_stack[-1].append(value_52)
                            value_53 = "["
                            value_54 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_53,))
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_52, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = local_t2p_l3598_14812506e4_6.get()
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_59)
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = "];"
                            value_65 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_64,))
                            _stmt_stack[-1].append(value_65)
                            value_66 = _Cell(value_65)
                            _stmt_stack[-1].append(value_66)
                            value_67 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_63, value_66)
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_57, value_68)
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_46, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = _roots.keep(_Vector([value_72], 1))
                            local_t2p_l3606_b4cf7dac01_73 = _roots.bind(_Cell(value_73))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_75 = _roots.keep(local_t2p_l3606_b4cf7dac01_73)
                        value_76 = value_75
                    value_77 = _Cell(value_76)
                    _stmt_stack[-1].append(value_77)
                    value_78 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_28, value_30, value_32, value_77)
                    _stmt_stack[-1].append(value_78)
                    value_79 = value_78
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_80 = local_t2p_l3602_9795715b15_10.get()
                        local_t2p_l3607_937cb7ac0a_80 = value_80
                        _roots.scopes[-1].append(local_t2p_l3607_937cb7ac0a_80)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_82 = local_t2p_l3607_937cb7ac0a_80
                        value_83 = _Cell(value_82)
                        _stmt_stack[-1].append(value_83)
                        value_84 = "write"
                        value_85 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_84,))
                        _stmt_stack[-1].append(value_85)
                        value_86 = _Cell(value_85)
                        _stmt_stack[-1].append(value_86)
                        value_87 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_83, value_86)
                        _stmt_stack[-1].append(value_87)
                        local_t2p_l3608_f134c9349f_87 = value_87
                        _roots.scopes[-1].append(local_t2p_l3608_f134c9349f_87)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_89 = local_t2p_l3607_937cb7ac0a_80
                        value_90 = _Cell(value_89)
                        _stmt_stack[-1].append(value_90)
                        value_91 = local_t2p_l3608_f134c9349f_87
                        value_92 = _Cell(value_91)
                        _stmt_stack[-1].append(value_92)
                        value_93 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_90, value_92)
                        _stmt_stack[-1].append(value_93)
                        local_t2p_l3609_e91a0c825a_93 = value_93
                        _roots.scopes[-1].append(local_t2p_l3609_e91a0c825a_93)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_95 = local_t2p_l3609_e91a0c825a_93
                    value_96 = _Cell(value_95)
                    _stmt_stack[-1].append(value_96)
                    value_97 = local_t2p_l3607_937cb7ac0a_80
                    value_98 = _Cell(value_97)
                    _stmt_stack[-1].append(value_98)
                    value_99 = local_t2p_l3608_f134c9349f_87
                    value_100 = _Cell(value_99)
                    _stmt_stack[-1].append(value_100)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_101 = "if (!"
                            value_102 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_101,))
                            _stmt_stack[-1].append(value_102)
                            value_103 = _Cell(value_102)
                            _stmt_stack[-1].append(value_103)
                            value_104 = local_t2p_l3596_87c73fa29a_4.get()
                            _stmt_stack[-1].append(value_104)
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_105)
                            _stmt_stack[-1].append(value_106)
                            value_107 = _Cell(value_106)
                            _stmt_stack[-1].append(value_107)
                            value_108 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = _Cell(value_108)
                            _stmt_stack[-1].append(value_109)
                            value_110 = ".call("
                            value_111 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_110,))
                            _stmt_stack[-1].append(value_111)
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_109, value_112)
                            _stmt_stack[-1].append(value_113)
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_103, value_114)
                            _stmt_stack[-1].append(value_115)
                            value_116 = _Cell(value_115)
                            _stmt_stack[-1].append(value_116)
                            value_117 = local_t2p_l3592_c1b0930991_0.get()
                            _stmt_stack[-1].append(value_117)
                            value_118 = _Cell(value_117)
                            _stmt_stack[-1].append(value_118)
                            value_119 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_118)
                            _stmt_stack[-1].append(value_119)
                            value_120 = _Cell(value_119)
                            _stmt_stack[-1].append(value_120)
                            value_121 = ", "
                            value_122 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_121,))
                            _stmt_stack[-1].append(value_122)
                            value_123 = _Cell(value_122)
                            _stmt_stack[-1].append(value_123)
                            value_124 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_120, value_123)
                            _stmt_stack[-1].append(value_124)
                            value_125 = _Cell(value_124)
                            _stmt_stack[-1].append(value_125)
                            value_126 = local_t2p_l3593_4711776dfb_1.get()
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_127)
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = ")) continue;"
                            value_131 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_130,))
                            _stmt_stack[-1].append(value_131)
                            value_132 = _Cell(value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_129, value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = _Cell(value_133)
                            _stmt_stack[-1].append(value_134)
                            value_135 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_125, value_134)
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_116, value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = _roots.keep(_Vector([value_138], 1))
                            local_t2p_l3610_62dade459a_139 = _roots.bind(_Cell(value_139))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_141 = _roots.keep(local_t2p_l3610_62dade459a_139)
                        value_142 = value_141
                    value_143 = _Cell(value_142)
                    _stmt_stack[-1].append(value_143)
                    value_144 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_96, value_98, value_100, value_143)
                    _stmt_stack[-1].append(value_144)
                    value_145 = value_144
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_146 = local_t2p_l3595_342de6727a_3.get()
                _stmt_stack[-1].append(value_146)
                value_147 = _Cell(value_146)
                _stmt_stack[-1].append(value_147)
                value_148 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsTruthy_133823____cb2a1d217b(state, value_147)
                if value_148:
                    _stmt_stack.append([])
                    try:
                        with _roots.heap.scope_context:
                            try:
                                value_149 = local_t2p_l3602_9795715b15_10.get()
                                local_t2p_l3611_5ec9bcf85d_149 = value_149
                                _roots.scopes[-1].append(local_t2p_l3611_5ec9bcf85d_149)
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_151 = local_t2p_l3611_5ec9bcf85d_149
                                value_152 = _Cell(value_151)
                                _stmt_stack[-1].append(value_152)
                                value_153 = "write"
                                value_154 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_153,))
                                _stmt_stack[-1].append(value_154)
                                value_155 = _Cell(value_154)
                                _stmt_stack[-1].append(value_155)
                                value_156 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_152, value_155)
                                _stmt_stack[-1].append(value_156)
                                local_t2p_l3612_339e56eea8_156 = value_156
                                _roots.scopes[-1].append(local_t2p_l3612_339e56eea8_156)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            _stmt_stack.append([])
                            try:
                                value_158 = local_t2p_l3611_5ec9bcf85d_149
                                value_159 = _Cell(value_158)
                                _stmt_stack[-1].append(value_159)
                                value_160 = local_t2p_l3612_339e56eea8_156
                                value_161 = _Cell(value_160)
                                _stmt_stack[-1].append(value_161)
                                value_162 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_159, value_161)
                                _stmt_stack[-1].append(value_162)
                                local_t2p_l3613_08e2632442_162 = value_162
                                _roots.scopes[-1].append(local_t2p_l3613_08e2632442_162)
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_164 = local_t2p_l3613_08e2632442_162
                            value_165 = _Cell(value_164)
                            _stmt_stack[-1].append(value_165)
                            value_166 = local_t2p_l3611_5ec9bcf85d_149
                            value_167 = _Cell(value_166)
                            _stmt_stack[-1].append(value_167)
                            value_168 = local_t2p_l3612_339e56eea8_156
                            value_169 = _Cell(value_168)
                            _stmt_stack[-1].append(value_169)
                            with _roots.heap.scope_context:
                                try:
                                    value_170 = local_t2p_l3595_342de6727a_3.get()
                                    value_171 = _Cell(value_170)
                                    value_172 = _Vector([value_171], 1)
                                    local_t2p_l3614_5a9ae36de9_172 = _roots.bind(_Cell(value_172))
                                finally:
                                    if _stmt_heap.tables:
                                        _stmt_heap.work += 1
                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                            _stmt_heap.collect()
                                value_174 = _roots.keep(local_t2p_l3614_5a9ae36de9_172)
                                value_175 = value_174
                            value_176 = _Cell(value_175)
                            _stmt_stack[-1].append(value_176)
                            value_177 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_165, value_167, value_169, value_176)
                            _stmt_stack[-1].append(value_177)
                            value_178 = value_177
                    except (_Return, _Thrown) as _stmt_error:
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
                        value_179 = local_t2p_l3594_412c319140_2.get()
                        _stmt_stack[-1].append(value_179)
                        value_180 = _Cell(value_179)
                        _stmt_stack[-1].append(value_180)
                        value_181 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_181)
                        value_182 = _Cell(value_181)
                        _stmt_stack[-1].append(value_182)
                        with _roots.heap.scope_context:
                            try:
                                value_183 = local_t2p_l3602_9795715b15_10.get()
                                value_184 = _Cell(value_183)
                                value_185 = _Vector([value_184], 1)
                                local_t2p_l3615_762fe5fef4_185 = _roots.bind(_Cell(value_185))
                            finally:
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_187 = _roots.keep(local_t2p_l3615_762fe5fef4_185)
                            value_188 = value_187
                        value_189 = _Cell(value_188)
                        _stmt_stack[-1].append(value_189)
                        value_190 = _Cell("body")
                        _stmt_stack[-1].append(value_190)
                        value_191 = _Cell(True)
                        _stmt_stack[-1].append(value_191)
                        value_192 = unit_232313f05355.fn_t2p_rt_core_ts_jsCallSource_90707____6305037eaa(state, value_180, value_182, value_189, value_190, value_191)
                        _stmt_stack[-1].append(value_192)
                    except (_Return, _Thrown) as _stmt_error:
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
                value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_193)
                return value_193
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460 = False
def fn____npm_cache_packages_e149b34141797f1bdf_797dcee460(state, local_t2p_l3758_ab56c9a8a7_0, local_t2p_l3759_f5007a57a2_1, local_t2p_l3760_4c1e7364e8_2, local_t2p_l3761_411e1eb87f_3, local_t2p_l3762_ab3a624ebd_4, local_t2p_l3763_1a13a39a73_5, local_t2p_l3764_7c9ce907e3_6, local_t2p_l3765_b28ac7dcf4_7, local_t2p_l3766_2c9d3d8f82_8):
    "Generated function: fn____npm_cache_packages_e149b34141797f1bdf_797dcee460"
    global _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460, unit_978244ecfe9e, unit_a28d0c353178, unit_a3f5c78ce292, unit_d79bc5f7d0bd, unit_eb829ee37b31, unit_f3e69b8f1871
    if not _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_c as unit_a3f5c78ce292
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_e as unit_f3e69b8f1871
        _linked_fn____npm_cache_packages_e149b34141797f1bdf_797dcee460 = True
    with state._heap.frame(state, (local_t2p_l3758_ab56c9a8a7_0, local_t2p_l3759_f5007a57a2_1, local_t2p_l3760_4c1e7364e8_2, local_t2p_l3761_411e1eb87f_3, local_t2p_l3762_ab3a624ebd_4, local_t2p_l3763_1a13a39a73_5, local_t2p_l3764_7c9ce907e3_6, local_t2p_l3765_b28ac7dcf4_7, local_t2p_l3766_2c9d3d8f82_8,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    try:
                        value_10 = local_t2p_l3766_2c9d3d8f82_8.get()
                        local_t2p_l3767_b7d83a01b8_10 = value_10
                        _roots.scopes[-1].append(local_t2p_l3767_b7d83a01b8_10)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_12 = local_t2p_l3767_b7d83a01b8_10
                        value_13 = _Cell(value_12)
                        _stmt_stack[-1].append(value_13)
                        value_14 = "write"
                        value_15 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_14,))
                        _stmt_stack[-1].append(value_15)
                        value_16 = _Cell(value_15)
                        _stmt_stack[-1].append(value_16)
                        value_17 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_13, value_16)
                        _stmt_stack[-1].append(value_17)
                        local_t2p_l3768_6715e27a3d_17 = value_17
                        _roots.scopes[-1].append(local_t2p_l3768_6715e27a3d_17)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_19 = local_t2p_l3767_b7d83a01b8_10
                        value_20 = _Cell(value_19)
                        _stmt_stack[-1].append(value_20)
                        value_21 = local_t2p_l3768_6715e27a3d_17
                        value_22 = _Cell(value_21)
                        _stmt_stack[-1].append(value_22)
                        value_23 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_20, value_22)
                        _stmt_stack[-1].append(value_23)
                        local_t2p_l3769_6b22329368_23 = value_23
                        _roots.scopes[-1].append(local_t2p_l3769_6b22329368_23)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_25 = local_t2p_l3769_6b22329368_23
                    value_26 = _Cell(value_25)
                    _stmt_stack[-1].append(value_26)
                    value_27 = local_t2p_l3767_b7d83a01b8_10
                    value_28 = _Cell(value_27)
                    _stmt_stack[-1].append(value_28)
                    value_29 = local_t2p_l3768_6715e27a3d_17
                    value_30 = _Cell(value_29)
                    _stmt_stack[-1].append(value_30)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_31 = ""
                            value_32 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_31,))
                            _stmt_stack[-1].append(value_32)
                            value_33 = _Cell(value_32)
                            _stmt_stack[-1].append(value_33)
                            value_34 = local_t2p_l3759_f5007a57a2_1.get()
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
                            value_40 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_33, value_39)
                            _stmt_stack[-1].append(value_40)
                            value_41 = _Cell(value_40)
                            _stmt_stack[-1].append(value_41)
                            value_42 = " = "
                            value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                            _stmt_stack[-1].append(value_43)
                            value_44 = _Cell(value_43)
                            _stmt_stack[-1].append(value_44)
                            value_45 = local_t2p_l3762_ab3a624ebd_4.get()
                            _stmt_stack[-1].append(value_45)
                            value_46 = _Cell(value_45)
                            _stmt_stack[-1].append(value_46)
                            value_47 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_46)
                            _stmt_stack[-1].append(value_47)
                            value_48 = _Cell(value_47)
                            _stmt_stack[-1].append(value_48)
                            value_49 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_48)
                            _stmt_stack[-1].append(value_49)
                            value_50 = _Cell(value_49)
                            _stmt_stack[-1].append(value_50)
                            value_51 = "("
                            value_52 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_51,))
                            _stmt_stack[-1].append(value_52)
                            value_53 = _Cell(value_52)
                            _stmt_stack[-1].append(value_53)
                            value_54 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_50, value_53)
                            _stmt_stack[-1].append(value_54)
                            value_55 = _Cell(value_54)
                            _stmt_stack[-1].append(value_55)
                            value_56 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_44, value_55)
                            _stmt_stack[-1].append(value_56)
                            value_57 = _Cell(value_56)
                            _stmt_stack[-1].append(value_57)
                            value_58 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_41, value_57)
                            _stmt_stack[-1].append(value_58)
                            value_59 = _Cell(value_58)
                            _stmt_stack[-1].append(value_59)
                            value_60 = local_t2p_l3760_4c1e7364e8_2.get()
                            _stmt_stack[-1].append(value_60)
                            value_61 = _Cell(value_60)
                            _stmt_stack[-1].append(value_61)
                            value_62 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_61)
                            _stmt_stack[-1].append(value_62)
                            value_63 = _Cell(value_62)
                            _stmt_stack[-1].append(value_63)
                            value_64 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_63)
                            _stmt_stack[-1].append(value_64)
                            value_65 = _Cell(value_64)
                            _stmt_stack[-1].append(value_65)
                            value_66 = ", "
                            value_67 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_66,))
                            _stmt_stack[-1].append(value_67)
                            value_68 = _Cell(value_67)
                            _stmt_stack[-1].append(value_68)
                            value_69 = local_t2p_l3761_411e1eb87f_3.get()
                            _stmt_stack[-1].append(value_69)
                            value_70 = _Cell(value_69)
                            _stmt_stack[-1].append(value_70)
                            value_71 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_70)
                            _stmt_stack[-1].append(value_71)
                            value_72 = _Cell(value_71)
                            _stmt_stack[-1].append(value_72)
                            value_73 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_72)
                            _stmt_stack[-1].append(value_73)
                            value_74 = _Cell(value_73)
                            _stmt_stack[-1].append(value_74)
                            value_75 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_68, value_74)
                            _stmt_stack[-1].append(value_75)
                            value_76 = _Cell(value_75)
                            _stmt_stack[-1].append(value_76)
                            value_77 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_65, value_76)
                            _stmt_stack[-1].append(value_77)
                            value_78 = _Cell(value_77)
                            _stmt_stack[-1].append(value_78)
                            value_79 = ", "
                            value_80 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_79,))
                            _stmt_stack[-1].append(value_80)
                            value_81 = _Cell(value_80)
                            _stmt_stack[-1].append(value_81)
                            value_82 = local_t2p_l3758_ab56c9a8a7_0.get()
                            _stmt_stack[-1].append(value_82)
                            value_83 = _Cell(value_82)
                            _stmt_stack[-1].append(value_83)
                            value_84 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_83)
                            _stmt_stack[-1].append(value_84)
                            value_85 = _Cell(value_84)
                            _stmt_stack[-1].append(value_85)
                            value_86 = ");"
                            value_87 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_86,))
                            _stmt_stack[-1].append(value_87)
                            value_88 = _Cell(value_87)
                            _stmt_stack[-1].append(value_88)
                            value_89 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_85, value_88)
                            _stmt_stack[-1].append(value_89)
                            value_90 = _Cell(value_89)
                            _stmt_stack[-1].append(value_90)
                            value_91 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_81, value_90)
                            _stmt_stack[-1].append(value_91)
                            value_92 = _Cell(value_91)
                            _stmt_stack[-1].append(value_92)
                            value_93 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_78, value_92)
                            _stmt_stack[-1].append(value_93)
                            value_94 = _Cell(value_93)
                            _stmt_stack[-1].append(value_94)
                            value_95 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_59, value_94)
                            _stmt_stack[-1].append(value_95)
                            value_96 = _Cell(value_95)
                            _stmt_stack[-1].append(value_96)
                            value_97 = _roots.keep(_Vector([value_96], 1))
                            local_t2p_l3770_548f13b218_97 = _roots.bind(_Cell(value_97))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_99 = _roots.keep(local_t2p_l3770_548f13b218_97)
                        value_100 = value_99
                    value_101 = _Cell(value_100)
                    _stmt_stack[-1].append(value_101)
                    value_102 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_26, value_28, value_30, value_101)
                    _stmt_stack[-1].append(value_102)
                    value_103 = value_102
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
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
                        value_104 = local_t2p_l3766_2c9d3d8f82_8.get()
                        local_t2p_l3771_11c297e8ba_104 = value_104
                        _roots.scopes[-1].append(local_t2p_l3771_11c297e8ba_104)
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_106 = local_t2p_l3771_11c297e8ba_104
                        value_107 = _Cell(value_106)
                        _stmt_stack[-1].append(value_107)
                        value_108 = "write"
                        value_109 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_108,))
                        _stmt_stack[-1].append(value_109)
                        value_110 = _Cell(value_109)
                        _stmt_stack[-1].append(value_110)
                        value_111 = unit_a3f5c78ce292.fn_t2p_rt_core_ts_jsPreparePropertyKey_1261_876b3a4293(state, value_107, value_110)
                        _stmt_stack[-1].append(value_111)
                        local_t2p_l3772_b90f084d91_111 = value_111
                        _roots.scopes[-1].append(local_t2p_l3772_b90f084d91_111)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_113 = local_t2p_l3771_11c297e8ba_104
                        value_114 = _Cell(value_113)
                        _stmt_stack[-1].append(value_114)
                        value_115 = local_t2p_l3772_b90f084d91_111
                        value_116 = _Cell(value_115)
                        _stmt_stack[-1].append(value_116)
                        value_117 = unit_f3e69b8f1871.fn_t2p_rt_core_ts_jsGetProperty_39724____29cbcb9504(state, value_114, value_116)
                        _stmt_stack[-1].append(value_117)
                        local_t2p_l3773_fc636313f6_117 = value_117
                        _roots.scopes[-1].append(local_t2p_l3773_fc636313f6_117)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_119 = local_t2p_l3773_fc636313f6_117
                    value_120 = _Cell(value_119)
                    _stmt_stack[-1].append(value_120)
                    value_121 = local_t2p_l3771_11c297e8ba_104
                    value_122 = _Cell(value_121)
                    _stmt_stack[-1].append(value_122)
                    value_123 = local_t2p_l3772_b90f084d91_111
                    value_124 = _Cell(value_123)
                    _stmt_stack[-1].append(value_124)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_125 = "if ("
                            value_126 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_125,))
                            _stmt_stack[-1].append(value_126)
                            value_127 = _Cell(value_126)
                            _stmt_stack[-1].append(value_127)
                            value_128 = local_t2p_l3759_f5007a57a2_1.get()
                            _stmt_stack[-1].append(value_128)
                            value_129 = _Cell(value_128)
                            _stmt_stack[-1].append(value_129)
                            value_130 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_129)
                            _stmt_stack[-1].append(value_130)
                            value_131 = _Cell(value_130)
                            _stmt_stack[-1].append(value_131)
                            value_132 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTemplateText_160023____15d7ae7c61(state, value_131)
                            _stmt_stack[-1].append(value_132)
                            value_133 = _Cell(value_132)
                            _stmt_stack[-1].append(value_133)
                            value_134 = " === INVALID) return INVALID;"
                            value_135 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_134,))
                            _stmt_stack[-1].append(value_135)
                            value_136 = _Cell(value_135)
                            _stmt_stack[-1].append(value_136)
                            value_137 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_133, value_136)
                            _stmt_stack[-1].append(value_137)
                            value_138 = _Cell(value_137)
                            _stmt_stack[-1].append(value_138)
                            value_139 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsAdd_365169____4a9a81983c(state, value_127, value_138)
                            _stmt_stack[-1].append(value_139)
                            value_140 = _Cell(value_139)
                            _stmt_stack[-1].append(value_140)
                            value_141 = _roots.keep(_Vector([value_140], 1))
                            local_t2p_l3774_ac82cef098_141 = _roots.bind(_Cell(value_141))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_143 = _roots.keep(local_t2p_l3774_ac82cef098_141)
                        value_144 = value_143
                    value_145 = _Cell(value_144)
                    _stmt_stack[-1].append(value_145)
                    value_146 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsCallPropertyMember_1301_97e55b6fac(state, value_120, value_122, value_124, value_145)
                    _stmt_stack[-1].append(value_146)
                    value_147 = value_146
            except (_Return, _Thrown) as _stmt_error:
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
                value_148 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_148)
                return value_148
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value
