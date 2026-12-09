/* 2XU H2-27 季節商品資訊（依原廠 H2-27 訂單表與型錄整理）
   只放商品本身的資訊（系列、機能、品項、上市批次）。不放價格、銷售目標、折扣。 */
window.SEASON_STORY = {
  season: {
    title: 'H2-27 商品資訊',
    lead: '2XU 這季 13 個系列，跑步線最大（Aero、Light Speed、Aero Trail），壓縮緊身褲與壓縮短褲仍是主力，襪子另成 Vectr、Fluid 兩條線。分 Drop 1–3 上市。',
    sections: [
      {
        h: '系列一覽',
        note: '款數依訂單系統內的款號計算；上市批次以商品卡為準。',
        table: {
          head: ['系列', '用途', '主要品項', '款數', '上市'],
          rows: [
            ['Aero', '跑步', '短褲、背心、短袖、長袖、外套、跑步背包', '42', 'Drop 1–3'],
            ['Light Speed', '跑步', '壓縮短褲、壓縮緊身褲、背心、小腿套', '27', 'Drop 1–3'],
            ['Aero Trail', '越野跑', '長袖、外套、短褲、護頸遮陽帽', '16', 'Drop 1–3'],
            ['X Core', '跑步／訓練', '壓縮上衣、壓縮短褲、緊身褲、小腿套', '14', 'Drop 1'],
            ['Vectr', '訓練', '機能襪（Cushion 中筒、1/4）', '12', 'Drop 1–3'],
            ['Recovery', '恢復', 'FIR 壓縮緊身褲、壓縮襪、臂套、腿套', '8', 'Drop 1'],
            ['Form', '女性訓練', '運動內衣、高腰壓縮緊身褲、壓縮短褲', '6', 'Drop 1–3'],
            ['Ignition', '冬季跑步', '保暖壓縮上衣、壓縮緊身褲、連帽上衣', '6', 'Drop 1–2'],
            ['Force', '訓練', '天絲寬版上衣、壓縮短褲、緊身褲', '5', 'Drop 1'],
            ['Signature', '運動休閒', 'Soft Jersey 短袖、長袖、背心、短褲', '5', 'Drop 1–2'],
            ['Basics／Fluid／Propel', '配件', '頭帶、止滑襪、泳鏡', '8', 'Drop 1–2']
          ]
        }
      },
      {
        h: '各系列重點',
        cards: [
          { t: 'Aero', pick: [{ sheet: 'Aero', n: 6 }], b: [
            '跑步主線，從短程慢跑到長距離都能穿',
            'Run Hydration Vest 跑步背包可放水壺、能量膠和備用衣物',
            'Aero Mesh 臂套有漸進式壓縮與 UPF 50+ 防曬'
          ] },
          { t: 'Light Speed', pick: [{ sheet: 'Light Speed', n: 6 }], b: [
            'MCS 模擬肌貼技術，針對膝、小腿等受衝擊部位穩定肌肉',
            '壓縮短褲與緊身褲款最多，是壓縮下身的主力系列',
            '帽款用近乎無重量的速乾網布'
          ] },
          { t: 'Aero Trail', pick: [{ sheet: 'Aero Trail', n: 6 }], b: [
            '越野跑專用，強調防曬與天候變化',
            'Trail 護頸遮陽帽：柔軟帽簷加速乾護頸布',
            '可收折帽款方便帶著跑'
          ] },
          { t: 'X Core', pick: [{ sheet: 'X Core', n: 6 }], b: [
            '核心壓縮系列，穩定動作、改善姿勢',
            'X 壓縮小腿套給出和緊身褲一樣的支撐，更輕更靈活',
            'Flex 臂套無縫輕量'
          ] },
          { t: 'Recovery', pick: [{ sheet: 'Recovery', n: 6 }], b: [
            'FIR 遠紅外線加重點壓縮，促進循環、減少疲勞',
            '阿基里斯腱中筒襪有 X-LOCK 固定足部',
            '適合訓練後、長途移動時穿'
          ] },
          { t: 'Form（女款）', pick: [{ sheet: 'Form', n: 6 }], b: [
            '高腰壓縮緊身褲有收納口袋，腰頭不往下捲',
            '挖背運動內衣包覆穩定',
            '柔軟霧面觸感'
          ] },
          { t: 'Vectr／Fluid 襪子', pick: [{ sheet: 'Vectr', n: 4 }, { sheet: 'Fluid', n: 2 }], b: [
            'Vectr Cushion 中筒與 1/4 襪，跑步機到越野都能穿',
            'Fluid 止滑襪腳底有矽膠顆粒，適合皮拉提斯、瑜伽',
            '有 3 入組'
          ] },
          { t: 'Force／Signature／Ignition', pick: [{ sheet: 'Force', n: 2 }, { sheet: 'Signature', n: 2 }, { sheet: 'Ignition', n: 2 }], b: [
            'Force：天絲混紡寬版上衣，訓練完直接穿出門',
            'Signature：Soft Jersey 日常款，訓練與休閒兩用',
            'Ignition：冬季保暖壓縮上衣'
          ] }
        ]
      }
    ],
    foot: '資料來源：2XU H2-27 原廠訂單表與型錄。實際到貨與規格以原廠為準。'
  }
};
