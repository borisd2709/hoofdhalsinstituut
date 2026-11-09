{
  tinnitus: 7,
  kaakpijn: 5,
  stress: 8,
  slaap: 4
}

<LineChart
 data={progressData}
>
  <Line
    dataKey="tinnitus"
    stroke="#8884d8"
  />
</LineChart>