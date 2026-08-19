module backend_dma #(
    parameter int W = 32,
    parameter int CW = 8
) (
    input  logic         clk,
    input  logic         rst_n,
    input  logic         start,
    input  logic [CW-1:0] length,
    output logic         busy,
    output logic         done,
    output logic [W-1:0] checksum
);
    logic [CW-1:0] count;

    always_ff @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            count    <= '0;
            busy     <= 1'b0;
            done     <= 1'b0;
            checksum <= '0;
        end else begin
            done <= 1'b0;
            if (start && !busy) begin
                count    <= length;
                busy     <= (length != '0);
                checksum <= {{(W-CW){1'b0}}, length};
                if (length == '0)
                    done <= 1'b1;
            end else if (busy) begin
                checksum <= {checksum[W-2:0], checksum[W-1]} ^ {{(W-CW){1'b0}}, count};
                if (count == {{(CW-1){1'b0}},1'b1}) begin
                    count <= '0;
                    busy  <= 1'b0;
                    done  <= 1'b1;
                end else begin
                    count <= count - 1'b1;
                end
            end
        end
    end
endmodule
