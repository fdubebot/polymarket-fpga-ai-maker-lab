module fair_price_core #(
    parameter int W = 24,
    parameter int ALPHA_SHIFT = 4
) (
    input  logic         clk,
    input  logic         rst,
    input  logic         in_valid,
    input  logic [W-1:0] px_in,
    output logic [W-1:0] fair_out
);

logic [W-1:0] fair_reg;
logic [W-1:0] delta;

always_ff @(posedge clk) begin
    if (rst) begin
        fair_reg <= '0;
    end else if (in_valid) begin
        if (px_in >= fair_reg) begin
            delta = (px_in - fair_reg) >> ALPHA_SHIFT;
            fair_reg <= fair_reg + delta;
        end else begin
            delta = (fair_reg - px_in) >> ALPHA_SHIFT;
            fair_reg <= fair_reg - delta;
        end
    end
end

assign fair_out = fair_reg;

endmodule
