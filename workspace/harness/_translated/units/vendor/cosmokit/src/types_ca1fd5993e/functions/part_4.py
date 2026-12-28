# Generated Python functions and control flow; no executable IR payload.
import math
import struct
import sys

from harness._translated._support import PortableFault, _Continue, _Break, _UNINITIALIZED, _MOVED, _Cell, _RecordFields, _FlatEnum, _reference_identity, _Function, _Tuple, _Vector, _Return, _Thrown, _Exit, _Abort, _CleanupScope, _Unwinding, _Heap, _WeakMap, _HostValue, _t2p_decimal_literal, _t2p_float_text, _host_process, os, _new_native_services
from harness._translated import _values as _storage
_linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4 = False
def fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4(state, local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4, local_t2p_l301_ffbfeb1fe0_5):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4, unit_3d0c4d3b503e, unit_51fda80c043a, unit_7b3fe7ddb961, unit_8bbb157562b1, unit_978244ecfe9e, unit_9cf40e83cb9a, unit_a28d0c353178, unit_ac2a4879f67a, unit_c5fed1039dd5, unit_d79bc5f7d0bd, unit_de618a50001c, unit_eb829ee37b31, unit_fa6768f26563
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4:
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_5 as unit_3d0c4d3b503e
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_0 as unit_51fda80c043a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_a as unit_7b3fe7ddb961
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_4 as unit_8bbb157562b1
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_2 as unit_978244ecfe9e
        from pcc_node_runtime.runtime.units.runtime_source import globals_ece9a4e60a as unit_9cf40e83cb9a
        from pcc_js.runtime.units.runtime_source import source_async_aa1ed7527a as unit_a28d0c353178
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_d as unit_ac2a4879f67a
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_6 as unit_c5fed1039dd5
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec import types as unit_d79bc5f7d0bd
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_f as unit_de618a50001c
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_9 as unit_eb829ee37b31
        from pcc_js.runtime.units.runtime_source import module_9a188926e6 as unit_fa6768f26563
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_fn_2728_95e70147f4 = True
    with state._heap.frame(state, (local_t2p_l296_e9b6d1fa5b_0, local_t2p_l297_2848b409cc_1, local_t2p_l298_485020c907_2, local_t2p_l299_75376850f1_3, local_t2p_l300_5837fcac6d_4, local_t2p_l301_ffbfeb1fe0_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = _Cell("hex")
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(False)
                _stmt_stack[-1].append(value_8)
                value_9 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_7, value_8)
                _stmt_stack[-1].append(value_9)
                local_t2p_l302_10e8864d93_9 = _roots.bind(_Cell(value_9))
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_11 = _Cell("buffer")
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(False)
                _stmt_stack[-1].append(value_12)
                value_13 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_11, value_12)
                _stmt_stack[-1].append(value_13)
                local_t2p_l303_3e82642130_13 = value_13
                _roots.scopes[-1].append(local_t2p_l303_3e82642130_13)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_15 = _Cell("Buffer")
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(True)
                _stmt_stack[-1].append(value_16)
                value_17 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalTypeof__1d07083721(state, value_15, value_16)
                value_18 = value_17
                value_19 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_18,))
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = "undefined"
                value_22 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_21,))
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_20, value_23)
                value_25 = not (value_24)
                value_26 = value_25
                value_27 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_26,))
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_28)
                if value_29:
                    _stmt_stack.append([])
                    try:
                        value_30 = local_t2p_l296_e9b6d1fa5b_0.get()
                        _stmt_stack[-1].append(value_30)
                        value_31 = _Cell(value_30)
                        _stmt_stack[-1].append(value_31)
                        value_32 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_31)
                        _stmt_stack[-1].append(value_32)
                        value_33 = _Cell(value_32)
                        _stmt_stack[-1].append(value_33)
                        value_34 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                        _stmt_stack[-1].append(value_34)
                        value_35 = _Cell(value_34)
                        _stmt_stack[-1].append(value_35)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                with _roots.heap.scope_context:
                                    with _roots.heap.statement_context:
                                        value_36 = _Cell("Buffer")
                                        _stmt_stack[-1].append(value_36)
                                        value_37 = _Cell(True)
                                        _stmt_stack[-1].append(value_37)
                                        value_38 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_36, value_37)
                                        _stmt_stack[-1].append(value_38)
                                        local_t2p_l304_f7bf752b09_38 = value_38
                                        _roots.scopes[-1].append(local_t2p_l304_f7bf752b09_38)
                                    with _roots.heap.statement_context:
                                        value_40 = local_t2p_l304_f7bf752b09_38
                                        value_41 = _Cell(value_40)
                                        _stmt_stack[-1].append(value_41)
                                        value_42 = "from"
                                        value_43 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_42,))
                                        _stmt_stack[-1].append(value_43)
                                        value_44 = _Cell(value_43)
                                        _stmt_stack[-1].append(value_44)
                                        value_45 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_41, value_44)
                                        _stmt_stack[-1].append(value_45)
                                        local_t2p_l305_b60955803d_45 = value_45
                                        _roots.scopes[-1].append(local_t2p_l305_b60955803d_45)
                                    with _roots.heap.statement_context:
                                        value_47 = local_t2p_l304_f7bf752b09_38
                                        value_48 = _Cell(value_47)
                                        _stmt_stack[-1].append(value_48)
                                        value_49 = local_t2p_l305_b60955803d_45
                                        value_50 = _Cell(value_49)
                                        _stmt_stack[-1].append(value_50)
                                        value_51 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_48, value_50)
                                        _stmt_stack[-1].append(value_51)
                                        local_t2p_l306_e215249c92_51 = value_51
                                        _roots.scopes[-1].append(local_t2p_l306_e215249c92_51)
                                    value_53 = local_t2p_l306_e215249c92_51
                                    value_54 = _Cell(value_53)
                                    _stmt_stack[-1].append(value_54)
                                    value_55 = local_t2p_l304_f7bf752b09_38
                                    value_56 = _Cell(value_55)
                                    _stmt_stack[-1].append(value_56)
                                    value_57 = local_t2p_l305_b60955803d_45
                                    value_58 = _Cell(value_57)
                                    _stmt_stack[-1].append(value_58)
                                    with _roots.heap.scope_context:
                                        try:
                                            value_59 = local_t2p_l301_ffbfeb1fe0_5.get()
                                            value_60 = _Cell(value_59)
                                            value_61 = "hex"
                                            value_62 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_61,))
                                            value_63 = _Cell(value_62)
                                            value_64 = _Vector([value_60, value_63], 2)
                                            local_t2p_l307_165bfd6498_64 = _roots.bind(_Cell(value_64))
                                        finally:
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_66 = _roots.keep(local_t2p_l307_165bfd6498_64)
                                        value_67 = value_66
                                    value_68 = _Cell(value_67)
                                    _stmt_stack[-1].append(value_68)
                                    value_69 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_54, value_56, value_58, value_68)
                                    _stmt_stack[-1].append(value_69)
                                    value_70 = value_69
                                value_71 = _Cell(value_70)
                                _stmt_stack[-1].append(value_71)
                                value_72 = _roots.keep(_Vector([value_71], 1))
                                local_t2p_l308_3e54626ab3_72 = _roots.bind(_Cell(value_72))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_74 = _roots.keep(local_t2p_l308_3e54626ab3_72)
                            value_75 = value_74
                        value_76 = _Cell(value_75)
                        _stmt_stack[-1].append(value_76)
                        value_77 = _Cell("fromSource")
                        _stmt_stack[-1].append(value_77)
                        value_78 = _Cell(True)
                        _stmt_stack[-1].append(value_78)
                        value_79 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_33, value_35, value_76, value_77, value_78)
                        _stmt_stack[-1].append(value_79)
                        _roots.operands[0].append(value_79)
                        return value_79
                    except (_Return, _Thrown) as _stmt_error:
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
                value_80 = local_t2p_l302_10e8864d93_9.get()
                _stmt_stack[-1].append(value_80)
                value_81 = _Cell(value_80)
                _stmt_stack[-1].append(value_81)
                value_82 = local_t2p_l301_ffbfeb1fe0_5.get()
                _stmt_stack[-1].append(value_82)
                value_83 = _Cell(value_82)
                _stmt_stack[-1].append(value_83)
                value_84 = _Cell("length")
                _stmt_stack[-1].append(value_84)
                value_85 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_83, value_84)
                _stmt_stack[-1].append(value_85)
                value_86 = _Cell(value_85)
                _stmt_stack[-1].append(value_86)
                value_87 = 2.0
                value_88 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_87,))
                _stmt_stack[-1].append(value_88)
                value_89 = _Cell(value_88)
                _stmt_stack[-1].append(value_89)
                value_90 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsRemainder_365479____9d070f5756(state, value_86, value_89)
                _stmt_stack[-1].append(value_90)
                value_91 = _Cell(value_90)
                _stmt_stack[-1].append(value_91)
                value_92 = 0.0
                value_93 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_92,))
                _stmt_stack[-1].append(value_93)
                value_94 = _Cell(value_93)
                _stmt_stack[-1].append(value_94)
                value_95 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsStrictEqual_116549____e66134da2f(state, value_91, value_94)
                value_96 = value_95
                value_97 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_96,))
                _stmt_stack[-1].append(value_97)
                value_98 = _Cell(value_97)
                _stmt_stack[-1].append(value_98)
                value_99 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_98)
                if value_99:
                    value_101 = local_t2p_l301_ffbfeb1fe0_5.get()
                    _stmt_stack[-1].append(value_101)
                    value_100 = value_101
                else:
                    with _roots.heap.scope_context:
                        try:
                            value_102 = local_t2p_l301_ffbfeb1fe0_5.get()
                            local_t2p_l309_1a90556cb8_102 = value_102
                            _roots.scopes[-1].append(local_t2p_l309_1a90556cb8_102)
                        finally:
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_104 = local_t2p_l309_1a90556cb8_102
                            value_105 = _Cell(value_104)
                            _stmt_stack[-1].append(value_105)
                            value_106 = "slice"
                            value_107 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_106,))
                            _stmt_stack[-1].append(value_107)
                            value_108 = _Cell(value_107)
                            _stmt_stack[-1].append(value_108)
                            value_109 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_105, value_108)
                            _stmt_stack[-1].append(value_109)
                            local_t2p_l310_3975a271aa_109 = value_109
                            _roots.scopes[-1].append(local_t2p_l310_3975a271aa_109)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        _stmt_stack.append([])
                        try:
                            value_111 = local_t2p_l309_1a90556cb8_102
                            value_112 = _Cell(value_111)
                            _stmt_stack[-1].append(value_112)
                            value_113 = local_t2p_l310_3975a271aa_109
                            value_114 = _Cell(value_113)
                            _stmt_stack[-1].append(value_114)
                            value_115 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_112, value_114)
                            _stmt_stack[-1].append(value_115)
                            local_t2p_l311_53ad2dc0e0_115 = value_115
                            _roots.scopes[-1].append(local_t2p_l311_53ad2dc0e0_115)
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_117 = local_t2p_l311_53ad2dc0e0_115
                        value_118 = _Cell(value_117)
                        _stmt_stack[-1].append(value_118)
                        value_119 = local_t2p_l309_1a90556cb8_102
                        value_120 = _Cell(value_119)
                        _stmt_stack[-1].append(value_120)
                        value_121 = local_t2p_l310_3975a271aa_109
                        value_122 = _Cell(value_121)
                        _stmt_stack[-1].append(value_122)
                        with _roots.heap.scope_context:
                            _stmt_stack.append([])
                            try:
                                value_123 = 0.0
                                value_124 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_123,))
                                _stmt_stack[-1].append(value_124)
                                value_125 = _Cell(value_124)
                                _stmt_stack[-1].append(value_125)
                                value_126 = local_t2p_l301_ffbfeb1fe0_5.get()
                                _stmt_stack[-1].append(value_126)
                                value_127 = _Cell(value_126)
                                _stmt_stack[-1].append(value_127)
                                value_128 = _Cell("length")
                                _stmt_stack[-1].append(value_128)
                                value_129 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_127, value_128)
                                _stmt_stack[-1].append(value_129)
                                value_130 = _Cell(value_129)
                                _stmt_stack[-1].append(value_130)
                                value_131 = 1.0
                                value_132 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_131,))
                                _stmt_stack[-1].append(value_132)
                                value_133 = _Cell(value_132)
                                _stmt_stack[-1].append(value_133)
                                value_134 = unit_3d0c4d3b503e.fn_t2p_rt_core_ts_jsSubtract_364772____5d07623b56(state, value_130, value_133)
                                _stmt_stack[-1].append(value_134)
                                value_135 = _Cell(value_134)
                                _stmt_stack[-1].append(value_135)
                                value_136 = _roots.keep(_Vector([value_125, value_135], 2))
                                local_t2p_l312_ab6f8b126c_136 = _roots.bind(_Cell(value_136))
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            value_138 = _roots.keep(local_t2p_l312_ab6f8b126c_136)
                            value_139 = value_138
                        value_140 = _Cell(value_139)
                        _stmt_stack[-1].append(value_140)
                        value_141 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_118, value_120, value_122, value_140)
                        _stmt_stack[-1].append(value_141)
                        value_142 = value_141
                    value_100 = value_142
                value_143 = _Cell(value_100)
                _stmt_stack[-1].append(value_143)
                value_144 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_81, value_143)
            except (_Return, _Thrown) as _stmt_error:
                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                    _stmt_stack[-2].append(_stmt_error.value)
                raise
            finally:
                _stmt_stack.pop()
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            _stmt_stack.append([])
            try:
                value_145 = local_t2p_l303_3e82642130_13
                value_146 = _Cell(value_145)
                _stmt_stack[-1].append(value_146)
                with _roots.heap.scope_context:
                    try:
                        value_147 = _Vector([], 0)
                        local_t2p_l313_f74b5ddcdd_147 = _roots.bind(_Cell(value_147))
                    finally:
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_149 = _roots.keep(local_t2p_l313_f74b5ddcdd_147)
                    value_150 = value_149
                value_151 = _Cell(value_150)
                _stmt_stack[-1].append(value_151)
                value_152 = unit_c5fed1039dd5.fn_t2p_rt_core_ts_jsArrayNew_63946____be07898c8d(state, value_151)
                _stmt_stack[-1].append(value_152)
                value_153 = _Cell(value_152)
                _stmt_stack[-1].append(value_153)
                value_154 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_146, value_153)
            except (_Return, _Thrown) as _stmt_error:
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
                        value_155 = _Cell("i")
                        _stmt_stack[-1].append(value_155)
                        value_156 = _Cell(True)
                        _stmt_stack[-1].append(value_156)
                        value_157 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleCell_5540____fea08c1373(state, value_155, value_156)
                        _stmt_stack[-1].append(value_157)
                        local_t2p_l314_1c638b37ab_157 = _roots.bind(_Cell(value_157))
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_159 = local_t2p_l314_1c638b37ab_157.get()
                        _stmt_stack[-1].append(value_159)
                        value_160 = _Cell(value_159)
                        _stmt_stack[-1].append(value_160)
                        value_161 = 0.0
                        value_162 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_161,))
                        _stmt_stack[-1].append(value_162)
                        value_163 = _Cell(value_162)
                        _stmt_stack[-1].append(value_163)
                        value_164 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleInitialize_7449_151b3fb398(state, value_160, value_163)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_165 = local_t2p_l314_1c638b37ab_157.get()
                        _stmt_stack[-1].append(value_165)
                        value_166 = _Cell(value_165)
                        _stmt_stack[-1].append(value_166)
                        value_167 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_166)
                        _stmt_stack[-1].append(value_167)
                        local_t2p_l314_1c638b37ab_157.value = value_167
                    except (_Return, _Thrown) as _stmt_error:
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
                                value_168 = local_t2p_l314_1c638b37ab_157.get()
                                _stmt_stack[-1].append(value_168)
                                value_169 = _Cell(value_168)
                                _stmt_stack[-1].append(value_169)
                                value_170 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_169)
                                _stmt_stack[-1].append(value_170)
                                value_171 = _Cell(value_170)
                                _stmt_stack[-1].append(value_171)
                                value_172 = local_t2p_l302_10e8864d93_9.get()
                                _stmt_stack[-1].append(value_172)
                                value_173 = _Cell(value_172)
                                _stmt_stack[-1].append(value_173)
                                value_174 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_173)
                                _stmt_stack[-1].append(value_174)
                                value_175 = _Cell(value_174)
                                _stmt_stack[-1].append(value_175)
                                value_176 = _Cell("length")
                                _stmt_stack[-1].append(value_176)
                                value_177 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_175, value_176)
                                _stmt_stack[-1].append(value_177)
                                value_178 = _Cell(value_177)
                                _stmt_stack[-1].append(value_178)
                                value_179 = _Cell("Lt")
                                _stmt_stack[-1].append(value_179)
                                value_180 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsRelational_365860____1bd45cf4f1(state, value_171, value_178, value_179)
                                value_181 = value_180
                                value_182 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(2, (value_181,))
                                _stmt_stack[-1].append(value_182)
                                value_183 = _Cell(value_182)
                                _stmt_stack[-1].append(value_183)
                                value_184 = unit_eb829ee37b31.fn_t2p_rt_core_ts_jsTruthy_133311____8408490ece(state, value_183)
                                value_185 = value_184
                            except (_Return, _Thrown) as _stmt_error:
                                if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                    _stmt_stack[-2].append(_stmt_error.value)
                                raise
                            finally:
                                _stmt_stack.pop()
                                if _stmt_heap.tables:
                                    _stmt_heap.work += 1
                                    if _stmt_heap.work >= _stmt_heap._poll_at:
                                        _stmt_heap.collect()
                            if not value_185:
                                break
                            try:
                                with _roots.heap.statement_context:
                                    with _roots.heap.scope_context:
                                        _stmt_stack.append([])
                                        try:
                                            value_186 = local_t2p_l303_3e82642130_13
                                            value_187 = _Cell(value_186)
                                            _stmt_stack[-1].append(value_187)
                                            value_188 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_187)
                                            _stmt_stack[-1].append(value_188)
                                            local_t2p_l315_124c45f2b1_188 = value_188
                                            _roots.scopes[-1].append(local_t2p_l315_124c45f2b1_188)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_190 = local_t2p_l315_124c45f2b1_188
                                            value_191 = _Cell(value_190)
                                            _stmt_stack[-1].append(value_191)
                                            value_192 = "push"
                                            value_193 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_192,))
                                            _stmt_stack[-1].append(value_193)
                                            value_194 = _Cell(value_193)
                                            _stmt_stack[-1].append(value_194)
                                            value_195 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_191, value_194)
                                            _stmt_stack[-1].append(value_195)
                                            local_t2p_l316_152145f1e3_195 = value_195
                                            _roots.scopes[-1].append(local_t2p_l316_152145f1e3_195)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        _stmt_stack.append([])
                                        try:
                                            value_197 = local_t2p_l315_124c45f2b1_188
                                            value_198 = _Cell(value_197)
                                            _stmt_stack[-1].append(value_198)
                                            value_199 = local_t2p_l316_152145f1e3_195
                                            value_200 = _Cell(value_199)
                                            _stmt_stack[-1].append(value_200)
                                            value_201 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_198, value_200)
                                            _stmt_stack[-1].append(value_201)
                                            local_t2p_l317_421895d534_201 = value_201
                                            _roots.scopes[-1].append(local_t2p_l317_421895d534_201)
                                        except (_Return, _Thrown) as _stmt_error:
                                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                _stmt_stack[-2].append(_stmt_error.value)
                                            raise
                                        finally:
                                            _stmt_stack.pop()
                                            if _stmt_heap.tables:
                                                _stmt_heap.work += 1
                                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                                    _stmt_heap.collect()
                                        value_203 = local_t2p_l317_421895d534_201
                                        value_204 = _Cell(value_203)
                                        _stmt_stack[-1].append(value_204)
                                        value_205 = local_t2p_l315_124c45f2b1_188
                                        value_206 = _Cell(value_205)
                                        _stmt_stack[-1].append(value_206)
                                        value_207 = local_t2p_l316_152145f1e3_195
                                        value_208 = _Cell(value_207)
                                        _stmt_stack[-1].append(value_208)
                                        def value_209():
                                            with _roots.heap.scope_context:
                                                with _roots.heap.statement_context:
                                                    value_210 = _Cell("parseInt")
                                                    _stmt_stack[-1].append(value_210)
                                                    value_211 = _Cell(True)
                                                    _stmt_stack[-1].append(value_211)
                                                    value_212 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_210, value_211)
                                                    _stmt_stack[-1].append(value_212)
                                                    value_213 = _Cell(value_212)
                                                    _stmt_stack[-1].append(value_213)
                                                    value_214 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                                                    _stmt_stack[-1].append(value_214)
                                                    value_215 = _Cell(value_214)
                                                    _stmt_stack[-1].append(value_215)
                                                    with _roots.heap.scope_context:
                                                        with _roots.heap.statement_context:
                                                            value_216 = ""
                                                            value_217 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_216,))
                                                            _stmt_stack[-1].append(value_217)
                                                            value_218 = _Cell(value_217)
                                                            _stmt_stack[-1].append(value_218)
                                                            value_219 = local_t2p_l302_10e8864d93_9.get()
                                                            _stmt_stack[-1].append(value_219)
                                                            value_220 = _Cell(value_219)
                                                            _stmt_stack[-1].append(value_220)
                                                            value_221 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_220)
                                                            _stmt_stack[-1].append(value_221)
                                                            value_222 = _Cell(value_221)
                                                            _stmt_stack[-1].append(value_222)
                                                            value_223 = local_t2p_l314_1c638b37ab_157.get()
                                                            _stmt_stack[-1].append(value_223)
                                                            value_224 = _Cell(value_223)
                                                            _stmt_stack[-1].append(value_224)
                                                            value_225 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_224)
                                                            _stmt_stack[-1].append(value_225)
                                                            value_226 = _Cell(value_225)
                                                            _stmt_stack[-1].append(value_226)
                                                            value_227 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_222, value_226)
                                                            _stmt_stack[-1].append(value_227)
                                                            value_228 = _Cell(value_227)
                                                            _stmt_stack[-1].append(value_228)
                                                            value_229 = unit_de618a50001c.fn_t2p_rt_core_ts_jsTemplateText_160248____1a5fb07779(state, value_228)
                                                            _stmt_stack[-1].append(value_229)
                                                            value_230 = _Cell(value_229)
                                                            _stmt_stack[-1].append(value_230)
                                                            value_231 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_218, value_230)
                                                            _stmt_stack[-1].append(value_231)
                                                            value_232 = _Cell(value_231)
                                                            _stmt_stack[-1].append(value_232)
                                                            value_233 = ""
                                                            value_234 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_233,))
                                                            _stmt_stack[-1].append(value_234)
                                                            value_235 = _Cell(value_234)
                                                            _stmt_stack[-1].append(value_235)
                                                            value_236 = local_t2p_l302_10e8864d93_9.get()
                                                            _stmt_stack[-1].append(value_236)
                                                            value_237 = _Cell(value_236)
                                                            _stmt_stack[-1].append(value_237)
                                                            value_238 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_237)
                                                            _stmt_stack[-1].append(value_238)
                                                            value_239 = _Cell(value_238)
                                                            _stmt_stack[-1].append(value_239)
                                                            value_240 = local_t2p_l314_1c638b37ab_157.get()
                                                            _stmt_stack[-1].append(value_240)
                                                            value_241 = _Cell(value_240)
                                                            _stmt_stack[-1].append(value_241)
                                                            value_242 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_241)
                                                            _stmt_stack[-1].append(value_242)
                                                            value_243 = _Cell(value_242)
                                                            _stmt_stack[-1].append(value_243)
                                                            value_244 = 1.0
                                                            value_245 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_244,))
                                                            _stmt_stack[-1].append(value_245)
                                                            value_246 = _Cell(value_245)
                                                            _stmt_stack[-1].append(value_246)
                                                            value_247 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_243, value_246)
                                                            _stmt_stack[-1].append(value_247)
                                                            value_248 = _Cell(value_247)
                                                            _stmt_stack[-1].append(value_248)
                                                            value_249 = unit_978244ecfe9e.fn_t2p_rt_core_ts_jsGetKey_353256____a0f529bad7(state, value_239, value_248)
                                                            _stmt_stack[-1].append(value_249)
                                                            value_250 = _Cell(value_249)
                                                            _stmt_stack[-1].append(value_250)
                                                            value_251 = unit_de618a50001c.fn_t2p_rt_core_ts_jsTemplateText_160248____1a5fb07779(state, value_250)
                                                            _stmt_stack[-1].append(value_251)
                                                            value_252 = _Cell(value_251)
                                                            _stmt_stack[-1].append(value_252)
                                                            value_253 = ""
                                                            value_254 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_253,))
                                                            _stmt_stack[-1].append(value_254)
                                                            value_255 = _Cell(value_254)
                                                            _stmt_stack[-1].append(value_255)
                                                            value_256 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_252, value_255)
                                                            _stmt_stack[-1].append(value_256)
                                                            value_257 = _Cell(value_256)
                                                            _stmt_stack[-1].append(value_257)
                                                            value_258 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_235, value_257)
                                                            _stmt_stack[-1].append(value_258)
                                                            value_259 = _Cell(value_258)
                                                            _stmt_stack[-1].append(value_259)
                                                            value_260 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_232, value_259)
                                                            _stmt_stack[-1].append(value_260)
                                                            value_261 = _Cell(value_260)
                                                            _stmt_stack[-1].append(value_261)
                                                            value_262 = 16.0
                                                            value_263 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_262,))
                                                            _stmt_stack[-1].append(value_263)
                                                            value_264 = _Cell(value_263)
                                                            _stmt_stack[-1].append(value_264)
                                                            value_265 = _roots.keep(_Vector([value_261, value_264], 2))
                                                            local_t2p_l318_9016ab678c_265 = _roots.bind(_Cell(value_265))
                                                        value_267 = _roots.keep(local_t2p_l318_9016ab678c_265)
                                                        value_268 = value_267
                                                    value_269 = _Cell(value_268)
                                                    _stmt_stack[-1].append(value_269)
                                                    value_270 = _Cell("parseInt")
                                                    _stmt_stack[-1].append(value_270)
                                                    value_271 = _Cell(True)
                                                    _stmt_stack[-1].append(value_271)
                                                    value_272 = unit_ac2a4879f67a.fn_t2p_rt_core_ts_jsCallSource_90195____fc89731b6c(state, value_213, value_215, value_269, value_270, value_271)
                                                    _stmt_stack[-1].append(value_272)
                                                    value_273 = _Cell(value_272)
                                                    _stmt_stack[-1].append(value_273)
                                                    value_274 = _roots.keep(_Vector([value_273], 1))
                                                    local_t2p_l319_55f9447d0a_274 = _roots.bind(_Cell(value_274))
                                                value_276 = _roots.keep(local_t2p_l319_55f9447d0a_274)
                                                value_277 = value_276
                                            return value_277
                                        value_278 = _roots.keep(value_209())
                                        value_279 = _Cell(value_278)
                                        _stmt_stack[-1].append(value_279)
                                        value_280 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_204, value_206, value_208, value_279)
                                        _stmt_stack[-1].append(value_280)
                                        value_281 = value_280
                            except _Continue:
                                pass
                            except _Break:
                                break
                            try:
                                _stmt_stack.append([])
                                try:
                                    value_282 = local_t2p_l314_1c638b37ab_157.get()
                                    _stmt_stack[-1].append(value_282)
                                    value_283 = _Cell(value_282)
                                    _stmt_stack[-1].append(value_283)
                                    value_284 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncNextIterationCell_f1a781de00(state, value_283)
                                    _stmt_stack[-1].append(value_284)
                                    local_t2p_l314_1c638b37ab_157.value = value_284
                                except (_Return, _Thrown) as _stmt_error:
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
                                        def value_285():
                                            with _roots.heap.scope_context:
                                                _stmt_stack.append([])
                                                try:
                                                    value_286 = local_t2p_l314_1c638b37ab_157.get()
                                                    _stmt_stack[-1].append(value_286)
                                                    value_287 = _Cell(value_286)
                                                    _stmt_stack[-1].append(value_287)
                                                    value_288 = _Cell("i")
                                                    _stmt_stack[-1].append(value_288)
                                                    value_289 = unit_fa6768f26563.fn_t2p_rt_module_ts_jsModuleReadNamed_7739__19bfa08d20(state, value_287, value_288)
                                                    _stmt_stack[-1].append(value_289)
                                                    local_t2p_l320_011cf9de93_289 = value_289
                                                    _roots.scopes[-1].append(local_t2p_l320_011cf9de93_289)
                                                except (_Return, _Thrown) as _stmt_error:
                                                    if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                                        _stmt_stack[-2].append(_stmt_error.value)
                                                    raise
                                                finally:
                                                    _stmt_stack.pop()
                                                    if _stmt_heap.tables:
                                                        _stmt_heap.work += 1
                                                        if _stmt_heap.work >= _stmt_heap._poll_at:
                                                            _stmt_heap.collect()
                                                with _roots.heap.scope_context:
                                                    with _roots.heap.statement_context:
                                                        value_291 = local_t2p_l320_011cf9de93_289
                                                        value_292 = _Cell(value_291)
                                                        _stmt_stack[-1].append(value_292)
                                                        value_293 = 2.0
                                                        value_294 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(3, (value_293,))
                                                        _stmt_stack[-1].append(value_294)
                                                        value_295 = _Cell(value_294)
                                                        _stmt_stack[-1].append(value_295)
                                                        value_296 = unit_51fda80c043a.fn_t2p_rt_core_ts_jsAdd_363335____7a36e3e1ec(state, value_292, value_295)
                                                        _stmt_stack[-1].append(value_296)
                                                        local_t2p_l321_fbd27d887b_296 = value_296
                                                        _roots.scopes[-1].append(local_t2p_l321_fbd27d887b_296)
                                                    with _roots.heap.statement_context:
                                                        value_298 = local_t2p_l314_1c638b37ab_157.get()
                                                        _stmt_stack[-1].append(value_298)
                                                        value_299 = _Cell(value_298)
                                                        _stmt_stack[-1].append(value_299)
                                                        value_300 = local_t2p_l321_fbd27d887b_296
                                                        value_301 = _Cell(value_300)
                                                        _stmt_stack[-1].append(value_301)
                                                        value_302 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncWriteCell_6136____db03af190a(state, value_299, value_301)
                                                    value_303 = local_t2p_l321_fbd27d887b_296
                                                    value_304 = value_303
                                                value_305 = _roots.keep(value_304)
                                            return value_305
                                        value_306 = _roots.keep(value_285())
                                        value_307 = value_306
                            except _Continue:
                                continue
                            except _Break:
                                break
            _stmt_stack.append([])
            try:
                with _roots.heap.scope_context:
                    _stmt_stack.append([])
                    try:
                        value_308 = _Cell("Uint8Array")
                        _stmt_stack[-1].append(value_308)
                        value_309 = _Cell(True)
                        _stmt_stack[-1].append(value_309)
                        value_310 = unit_9cf40e83cb9a.fn_t2p_rt_globals_ts_jsBrowserGlobalRead_36_25037ac184(state, value_308, value_309)
                        _stmt_stack[-1].append(value_310)
                        local_t2p_l322_de35ee4485_310 = value_310
                        _roots.scopes[-1].append(local_t2p_l322_de35ee4485_310)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_312 = local_t2p_l322_de35ee4485_310
                        value_313 = _Cell(value_312)
                        _stmt_stack[-1].append(value_313)
                        value_314 = "from"
                        value_315 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428(4, (value_314,))
                        _stmt_stack[-1].append(value_315)
                        value_316 = _Cell(value_315)
                        _stmt_stack[-1].append(value_316)
                        value_317 = unit_7b3fe7ddb961.fn_t2p_rt_core_ts_jsPreparePropertyKey_1256_5d48b18567(state, value_313, value_316)
                        _stmt_stack[-1].append(value_317)
                        local_t2p_l323_ed570822ba_317 = value_317
                        _roots.scopes[-1].append(local_t2p_l323_ed570822ba_317)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    _stmt_stack.append([])
                    try:
                        value_319 = local_t2p_l322_de35ee4485_310
                        value_320 = _Cell(value_319)
                        _stmt_stack[-1].append(value_320)
                        value_321 = local_t2p_l323_ed570822ba_317
                        value_322 = _Cell(value_321)
                        _stmt_stack[-1].append(value_322)
                        value_323 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsGetProperty_39212____b105066dca(state, value_320, value_322)
                        _stmt_stack[-1].append(value_323)
                        local_t2p_l324_b4cf9a5979_323 = value_323
                        _roots.scopes[-1].append(local_t2p_l324_b4cf9a5979_323)
                    except (_Return, _Thrown) as _stmt_error:
                        if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                            _stmt_stack[-2].append(_stmt_error.value)
                        raise
                    finally:
                        _stmt_stack.pop()
                        if _stmt_heap.tables:
                            _stmt_heap.work += 1
                            if _stmt_heap.work >= _stmt_heap._poll_at:
                                _stmt_heap.collect()
                    value_325 = local_t2p_l324_b4cf9a5979_323
                    value_326 = _Cell(value_325)
                    _stmt_stack[-1].append(value_326)
                    value_327 = local_t2p_l322_de35ee4485_310
                    value_328 = _Cell(value_327)
                    _stmt_stack[-1].append(value_328)
                    value_329 = local_t2p_l323_ed570822ba_317
                    value_330 = _Cell(value_329)
                    _stmt_stack[-1].append(value_330)
                    with _roots.heap.scope_context:
                        _stmt_stack.append([])
                        try:
                            value_331 = local_t2p_l303_3e82642130_13
                            value_332 = _Cell(value_331)
                            _stmt_stack[-1].append(value_332)
                            value_333 = unit_a28d0c353178.fn_t2p_rt_async_ts_jsAsyncReadCell_5943____57f157d117(state, value_332)
                            _stmt_stack[-1].append(value_333)
                            value_334 = _Cell(value_333)
                            _stmt_stack[-1].append(value_334)
                            value_335 = _roots.keep(_Vector([value_334], 1))
                            local_t2p_l325_70cef00322_335 = _roots.bind(_Cell(value_335))
                        except (_Return, _Thrown) as _stmt_error:
                            if _stmt_error.value is not None and not isinstance(_stmt_error.value, (float, int, str, bytes)):
                                _stmt_stack[-2].append(_stmt_error.value)
                            raise
                        finally:
                            _stmt_stack.pop()
                            if _stmt_heap.tables:
                                _stmt_heap.work += 1
                                if _stmt_heap.work >= _stmt_heap._poll_at:
                                    _stmt_heap.collect()
                        value_337 = _roots.keep(local_t2p_l325_70cef00322_335)
                        value_338 = value_337
                    value_339 = _Cell(value_338)
                    _stmt_stack[-1].append(value_339)
                    value_340 = unit_8bbb157562b1.fn_t2p_rt_core_ts_jsCallPropertyMember_1296_39e3bd0e37(state, value_326, value_328, value_330, value_339)
                    _stmt_stack[-1].append(value_340)
                    value_341 = value_340
                value_342 = _Cell(value_341)
                _stmt_stack[-1].append(value_342)
                value_343 = _Cell("buffer")
                _stmt_stack[-1].append(value_343)
                value_344 = unit_de618a50001c.fn_t2p_rt_core_ts_jsGet_38995____309db92e16(state, value_342, value_343)
                _stmt_stack[-1].append(value_344)
                _roots.operands[0].append(value_344)
                return value_344
            except (_Return, _Thrown) as _stmt_error:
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
                value_345 = unit_d79bc5f7d0bd.Type_t2p_rt_core_ts_JsValue_977____173020b428._empty_0
                _roots.operands[0].append(value_345)
                return value_345
            finally:
                if _stmt_heap.tables:
                    _stmt_heap.work += 1
                    if _stmt_heap.work >= _stmt_heap._poll_at:
                        _stmt_heap.collect()
            return None
        except _Return as returned:
            return returned.value

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769(state, local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4, local_t2p_l373_fd1ef3ff75_5):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769, unit_0d6800c00f43, unit_4d89f1d7a209
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_5 as unit_0d6800c00f43
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_57_3657e40769 = True
    with state._heap.frame(state, (local_t2p_l368_362cc58a57_0, local_t2p_l369_94f30f14f9_1, local_t2p_l370_2b87c65c33_2, local_t2p_l371_6ecd3c440e_3, local_t2p_l372_e9c71ca793_4, local_t2p_l373_fd1ef3ff75_5,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_7 = local_t2p_l368_362cc58a57_0.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l369_94f30f14f9_1.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l373_fd1ef3ff75_5.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = local_t2p_l370_2b87c65c33_2.get()
                _stmt_stack[-1].append(value_13)
                value_14 = _Cell(value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = local_t2p_l371_6ecd3c440e_3.get()
                _stmt_stack[-1].append(value_15)
                value_16 = _Cell(value_15)
                _stmt_stack[-1].append(value_16)
                value_17 = local_t2p_l372_e9c71ca793_4.get()
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(value_17)
                _stmt_stack[-1].append(value_18)
                value_19 = local_t2p_l373_fd1ef3ff75_5.get()
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = _Cell(0.0)
                _stmt_stack[-1].append(value_21)
                value_22 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_20, value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(value_22)
                _stmt_stack[-1].append(value_23)
                value_24 = local_t2p_l373_fd1ef3ff75_5.get()
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = _Cell(1.0)
                _stmt_stack[-1].append(value_26)
                value_27 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_25, value_26)
                _stmt_stack[-1].append(value_27)
                value_28 = _Cell(value_27)
                _stmt_stack[-1].append(value_28)
                value_29 = unit_0d6800c00f43.fn_vendor_cosmokit_src_types_ts_t2p_fn_5748_971e474242(state, value_8, value_10, value_12, value_14, value_16, value_18, value_23, value_28)
                _stmt_stack[-1].append(value_29)
                _roots.operands[0].append(value_29)
                return value_29
            except (_Return, _Thrown) as _stmt_error:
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

_linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5 = False
def fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5(state, local_t2p_l537_b6bbef3564_0, local_t2p_l538_5b7157ca52_1, local_t2p_l539_8d81df9e6d_2, local_t2p_l540_bee0969299_3):
    "Generated function: fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5"
    global _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5, unit_435a03445ff2, unit_4d89f1d7a209
    if not _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5:
        from harness._translated.units.vendor.cosmokit.src.types_ca1fd5993e.functions import part_d as unit_435a03445ff2
        from pcc_js.runtime.units.runtime_source.core_ff9330b8ec.functions import part_1 as unit_4d89f1d7a209
        _linked_fn_vendor_cosmokit_src_types_ts_t2p_call_ve_c0f5cd17f5 = True
    with state._heap.frame(state, (local_t2p_l537_b6bbef3564_0, local_t2p_l538_5b7157ca52_1, local_t2p_l539_8d81df9e6d_2, local_t2p_l540_bee0969299_3,)) as _roots:
        _stmt_stack = _roots.operands
        _stmt_heap = _roots.heap
        try:
            _stmt_stack.append([])
            try:
                value_5 = local_t2p_l538_5b7157ca52_1.get()
                _stmt_stack[-1].append(value_5)
                value_6 = _Cell(value_5)
                _stmt_stack[-1].append(value_6)
                value_7 = local_t2p_l540_bee0969299_3.get()
                _stmt_stack[-1].append(value_7)
                value_8 = _Cell(value_7)
                _stmt_stack[-1].append(value_8)
                value_9 = local_t2p_l537_b6bbef3564_0.get()
                _stmt_stack[-1].append(value_9)
                value_10 = _Cell(value_9)
                _stmt_stack[-1].append(value_10)
                value_11 = local_t2p_l540_bee0969299_3.get()
                _stmt_stack[-1].append(value_11)
                value_12 = _Cell(value_11)
                _stmt_stack[-1].append(value_12)
                value_13 = _Cell(0.0)
                _stmt_stack[-1].append(value_13)
                value_14 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_12, value_13)
                _stmt_stack[-1].append(value_14)
                value_15 = _Cell(value_14)
                _stmt_stack[-1].append(value_15)
                value_16 = local_t2p_l540_bee0969299_3.get()
                _stmt_stack[-1].append(value_16)
                value_17 = _Cell(value_16)
                _stmt_stack[-1].append(value_17)
                value_18 = _Cell(1.0)
                _stmt_stack[-1].append(value_18)
                value_19 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_17, value_18)
                _stmt_stack[-1].append(value_19)
                value_20 = _Cell(value_19)
                _stmt_stack[-1].append(value_20)
                value_21 = local_t2p_l540_bee0969299_3.get()
                _stmt_stack[-1].append(value_21)
                value_22 = _Cell(value_21)
                _stmt_stack[-1].append(value_22)
                value_23 = _Cell(2.0)
                _stmt_stack[-1].append(value_23)
                value_24 = unit_4d89f1d7a209.fn_t2p_rt_core_ts_jsArg_101804____fb0c104eaa(state, value_22, value_23)
                _stmt_stack[-1].append(value_24)
                value_25 = _Cell(value_24)
                _stmt_stack[-1].append(value_25)
                value_26 = unit_435a03445ff2.fn_vendor_cosmokit_src_types_ts_deepEqual_5_4735166f09(state, value_6, value_8, value_10, value_15, value_20, value_25)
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
